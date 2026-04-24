#!/usr/bin/env python3
"""Enrich URLs from new_resources.txt into a schema-conforming JSON file in data/incoming/.

Workflow
  1. Append URLs to new_resources.txt (one per line; blank lines and # comments ignored).
  2. Put ANTHROPIC_API_KEY in a .env file at the repo root (or export it).
  3. python3 enricher.py [--dry] [--model MODEL]
       - fetches each URL (GET with short timeout), pulls <title> + OG/meta tags
       - asks Claude to emit one schema-conforming JSON object per URL
       - writes data/incoming/submissions-<YYYYMMDD-HHMMSS>.json
       - removes processed URLs from new_resources.txt and appends them to
         new_resources.processed.txt (failures stay in the inbox for retry)
  4. python3 validate.py    # sanity-check the new file
  5. python3 merge.py       # dedupe + id-assign + append to data/resources.json

Dependencies
  pip install anthropic requests

Notes
  - status is set to "pending" (these are user submissions, not yet human-reviewed).
  - id is left empty — merge.py assigns the final rN id.
  - The long system prompt is sent with prompt caching, so a batch of URLs only
    pays the full system-prompt cost once.
"""
import argparse, datetime, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
DATA = ROOT / "data"
INCOMING = DATA / "incoming"
INBOX = ROOT / "new_resources.txt"
ARCHIVE = ROOT / "new_resources.processed.txt"
ENV = ROOT / ".env"

DEFAULT_MODEL = "claude-sonnet-4-6"


def load_env():
    """Minimal .env loader. KEY=VALUE per line; ignores blanks and # comments."""
    if not ENV.exists():
        return
    for line in ENV.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def read_urls():
    if not INBOX.exists():
        return []
    urls = []
    for line in INBOX.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if not s.startswith("http"):
            print(f"  skip (not a url): {s}")
            continue
        urls.append(s)
    # de-dup while preserving order
    seen, out = set(), []
    for u in urls:
        if u in seen:
            continue
        seen.add(u)
        out.append(u)
    return out


def fetch_meta(url):
    import requests
    try:
        r = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0 (ArchHub enricher)"},
            allow_redirects=True,
        )
        html = r.text[:200_000]  # cap
    except Exception as e:
        return {"url": url, "error": str(e)}

    def find(pat, default=""):
        m = re.search(pat, html, re.IGNORECASE | re.DOTALL)
        return (m.group(1).strip() if m else default)[:500]

    return {
        "url": url,
        "final_url": r.url,
        "status": r.status_code,
        "title": find(r"<title[^>]*>(.*?)</title>"),
        "description": find(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']'),
        "og_title": find(r'<meta\s+property=["\']og:title["\']\s+content=["\'](.*?)["\']'),
        "og_description": find(r'<meta\s+property=["\']og:description["\']\s+content=["\'](.*?)["\']'),
        "og_type": find(r'<meta\s+property=["\']og:type["\']\s+content=["\'](.*?)["\']'),
        "og_site": find(r'<meta\s+property=["\']og:site_name["\']\s+content=["\'](.*?)["\']'),
        "author_meta": find(r'<meta\s+name=["\']author["\']\s+content=["\'](.*?)["\']'),
    }


SYSTEM_TMPL = """You are a senior software/solution architect curating an open directory of software-architecture learning resources. Given a URL and its page metadata, produce exactly one JSON object conforming to the schema below. It will be merged into an existing directory after automated validation and a human review.

Return ONLY the JSON object — no prose, no markdown fences, no commentary.

SCHEMA (all fields required; use null where noted)
{
  "id": "",
  "type": "Book | Framework | Blog | Course | Tool | Podcast | YouTube | Community | Reference | Conference | Kata | GH Repo",
  "title": "string",
  "author": "string (person or org — the byline a reader would recognize)",
  "publisher": "string or null",
  "year": number,
  "updated_year": number or null,
  "level": "Beginner | Intermediate | Advanced | All",
  "language": "English",
  "domain": ["array of values from the controlled list — min 1 Practice, soft-cap 3 total"],
  "tags": ["lowercase free-form keywords, 1–5 items"],
  "duration": "string or null (e.g. '320 pages', '6h video', '12 weeks')",
  "price": "string or null (e.g. 'Free', '$49', 'Subscription')",
  "url": "canonical publisher URL — no affiliate params",
  "cover_url": null,
  "official": boolean,
  "blurb": "string ≤200 chars, declarative, no marketing language",
  "takeaway": "string ≤160 chars, starts with a verb or 'How to…'",
  "prereq": "string or null",
  "status": "pending"
}

STRICT JSON RULES
- All values on a single line. No line breaks inside string values, especially URLs.
- "type" is separate from "domain[]". Do NOT repeat the type value inside domain[].
- "id" must be "" (empty string). The merger assigns ids.
- "status" must be "pending".
- Strip tracking params from the URL (?utm_*, ?tag=, ?gclid, ?ref=, ?fbclid).
- Prefer the canonical publisher URL over retailers/aggregators. Amazon is a last resort.

CONTROLLED TAXONOMY (domain values only)

Practices (pick ≥1 per entry):
  {{PRACTICES}}

Concepts (pick 0+ per entry):
  {{CONCEPTS}}

TYPE HEURISTICS
- github.com/<user>/<repo> → "GH Repo" (awesome-lists, roadmaps, sample codebases). Use "Tool" only if the repo's primary value is the running product.
- oreilly.com / manning.com / nostarch.com / pragprog.com / book publisher pages → "Book"
- coursera / udemy / pluralsight / educative / linkedin learning course pages → "Course"
- substack.com / medium.com publication / personal author blog → "Blog"
  - For Substack set publisher="Substack"; for Medium publications set publisher="Medium". author is the person or org, not the platform.
- youtube.com/channel or /c/ or /@handle → "YouTube"
- podcast site or episode directory → "Podcast"
- conference site → "Conference"
- docs.* / *.io reference / language or framework spec → "Reference"
- discord/slack community or forum → "Community"

QUALITY CUES
- If the URL points to a single blog post or YouTube video (not a channel), treat it as the smallest reasonable learning resource and set a descriptive title, but prefer the parent publication/channel when the URL clearly belongs to one.
- level: be honest. A 10-minute intro video is Beginner; "Designing Data-Intensive Applications" is Advanced.
- blurb: declarative description, no marketing adjectives.
- takeaway: ≤160 chars, starts with a verb or "How to…", concrete.
- Today's date is {{TODAY}} — use the current year if nothing on the page indicates otherwise.
"""


def build_system():
    tax = json.loads((DATA / "taxonomy.json").read_text(encoding="utf-8"))
    return (
        SYSTEM_TMPL
        .replace("{{PRACTICES}}", ", ".join(tax["domains"]["practices"]))
        .replace("{{CONCEPTS}}", ", ".join(tax["domains"]["concepts"]))
        .replace("{{TODAY}}", datetime.date.today().isoformat())
    )


def enrich_one(client, model, system, meta):
    user_msg = (
        f"URL: {meta['url']}\n"
        f"Final URL after redirects: {meta.get('final_url', meta['url'])}\n"
        f"HTTP status: {meta.get('status','?')}\n"
        f"Page <title>: {meta.get('title','')}\n"
        f"OG title: {meta.get('og_title','')}\n"
        f"Meta description: {meta.get('description','')}\n"
        f"OG description: {meta.get('og_description','')}\n"
        f"OG type: {meta.get('og_type','')}\n"
        f"OG site_name: {meta.get('og_site','')}\n"
        f"Meta author: {meta.get('author_meta','')}\n\n"
        "Produce the JSON object now."
    )
    resp = client.messages.create(
        model=model,
        max_tokens=1024,
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user_msg}],
    )
    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    i, j = text.find("{"), text.rfind("}")
    if i == -1 or j == -1:
        raise ValueError(f"no JSON object in response: {text[:200]!r}")
    return json.loads(text[i:j + 1])


def rewrite_inbox(processed):
    """Drop processed URL lines from the inbox; preserve comments, blank lines, and unprocessed URLs."""
    if not INBOX.exists():
        return
    processed_set = set(processed)
    lines = INBOX.read_text(encoding="utf-8").splitlines()
    kept = [ln for ln in lines if ln.strip() not in processed_set]
    INBOX.write_text("\n".join(kept) + ("\n" if kept else ""), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Enrich URLs from new_resources.txt into data/incoming/*.json.")
    ap.add_argument("--dry", action="store_true", help="show what would be written, but don't touch any files")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"Anthropic model (default: {DEFAULT_MODEL})")
    args = ap.parse_args()

    load_env()

    urls = read_urls()
    if not urls:
        print(f"No URLs in {INBOX.name}. Add URLs (one per line) and re-run.")
        return

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set. Add it to .env at the repo root or export it.")
        sys.exit(1)

    try:
        import anthropic  # noqa: F401
    except ImportError:
        print("Missing dependency. Install: pip install anthropic requests")
        sys.exit(1)
    try:
        import requests  # noqa: F401
    except ImportError:
        print("Missing dependency. Install: pip install anthropic requests")
        sys.exit(1)

    import anthropic as _anthropic
    client = _anthropic.Anthropic()
    system = build_system()

    results, processed, failures = [], [], []
    for url in urls:
        print(f"\n── {url} ──")
        meta = fetch_meta(url)
        if "error" in meta:
            print(f"  fetch failed: {meta['error']} — leaving in inbox for retry")
            failures.append(url)
            continue
        print(f"  title: {meta.get('title','')[:80]}")
        try:
            entry = enrich_one(client, args.model, system, meta)
            # force status=pending and empty id regardless of what Claude returned
            entry["status"] = "pending"
            entry["id"] = ""
            results.append(entry)
            processed.append(url)
            print(f"  enriched: type={entry.get('type')!r} title={str(entry.get('title',''))[:60]!r}")
        except Exception as e:
            print(f"  enrichment failed: {e} — leaving in inbox for retry")
            failures.append(url)

    print("\n" + "=" * 60)
    print(f"enriched: {len(results)} | failures: {len(failures)}")

    if args.dry:
        print("DRY RUN — no files written.")
        if results:
            print("\nPreview (first 2):\n" + json.dumps(results[:2], indent=2, ensure_ascii=False))
        return

    if not results:
        print("Nothing to write.")
        return

    INCOMING.mkdir(exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    out = INCOMING / f"submissions-{stamp}.json"
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")

    with ARCHIVE.open("a", encoding="utf-8") as f:
        f.write(f"# processed {datetime.datetime.now().isoformat()}\n")
        for u in processed:
            f.write(u + "\n")
    rewrite_inbox(processed)
    print(f"archived {len(processed)} URL(s) to {ARCHIVE.name}; {len(failures)} left in {INBOX.name}")
    print("\nNext: python3 validate.py  &&  python3 merge.py --dry")


if __name__ == "__main__":
    main()
