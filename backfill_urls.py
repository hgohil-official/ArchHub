#!/usr/bin/env python3
"""Backfill canonical URLs for resources.json entries where url is "" / "#" / null.

Uses Claude to look up each placeholder resource by title + author + type + year + blurb,
and returns the canonical publisher URL. Skips any resource Claude isn't confident about.

Setup (one-time):
  pip install anthropic
  echo ANTHROPIC_API_KEY=sk-ant-... > .env

Usage:
  python3 backfill_urls.py            # calls API, updates resources.json
  python3 backfill_urls.py --dry      # prints what it would change, no write
  python3 backfill_urls.py --limit 10 # cap the number of API calls (useful for sampling)

Notes:
  - Only the `url` field is updated. No other fields are touched.
  - If Claude cannot find a high-confidence canonical URL, the entry stays as-is.
  - Uses prompt caching on the system prompt so a full 68-entry pass pays system cost once.
"""
import argparse, datetime, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
DATA = ROOT / "data"
RESOURCES = DATA / "resources.json"
ENV = ROOT / ".env"

DEFAULT_MODEL = "claude-sonnet-4-6"


def load_env():
    if not ENV.exists():
        return
    for line in ENV.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def needs_url(r):
    u = r.get("url")
    return not u or u == "#"


SYSTEM = """You are a librarian for a curated software-architecture resource directory. Given a resource description (title, author, type, year, blurb), return the canonical official URL where this resource can be found.

Rules:
- Return ONLY a JSON object: {"url": "https://..."} or {"url": null} if you are not confident.
- Prefer publisher/vendor/author canonical pages over retailers. O'Reilly, Manning, Pragmatic Bookshelf, Addison-Wesley, publisher's own site are all fine for Books. For blogs, the author's own domain. For GitHub repos, the github.com URL. For conferences, the official conference site. For frameworks (like TOGAF, C4 Model), the official framework site.
- Strip all tracking parameters (utm_*, tag, ref, gclid, fbclid).
- No Amazon unless there is literally no alternative publisher page.
- No affiliate links.
- If you cannot find a stable canonical URL with high confidence, return {"url": null}. It is better to return null than a guessed URL.
- No prose, no markdown fences, no explanations — just the JSON object.
"""


def ask_claude(client, model, r):
    user = (
        f"Title: {r.get('title','')}\n"
        f"Author: {r.get('author','')}\n"
        f"Type: {r.get('type','')}\n"
        f"Year: {r.get('year','')}\n"
        f"Publisher: {r.get('publisher') or 'unknown'}\n"
        f"Blurb: {r.get('blurb','')}\n"
        f"Domain: {', '.join(r.get('domain') or [])}\n\n"
        'Return {"url": "..."} or {"url": null}.'
    )
    resp = client.messages.create(
        model=model,
        max_tokens=256,
        system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user}],
    )
    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    i, j = text.find("{"), text.rfind("}")
    if i == -1 or j == -1:
        return None
    try:
        obj = json.loads(text[i:j + 1])
    except json.JSONDecodeError:
        return None
    url = obj.get("url")
    if not url or not isinstance(url, str) or not url.startswith(("http://", "https://")):
        return None
    # strip tracking
    url = re.sub(r"[?&](utm_[^&=]+|tag|ref|gclid|fbclid)=[^&]*", "", url)
    url = re.sub(r"[?&]+$", "", url)
    return url


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="cap API calls (0 = no cap)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    args = ap.parse_args()

    load_env()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY not set. Add to .env at the repo root or export it.")
        sys.exit(1)
    try:
        import anthropic
    except ImportError:
        print("Missing dependency: pip install anthropic")
        sys.exit(1)

    resources = json.loads(RESOURCES.read_text(encoding="utf-8"))
    placeholders = [r for r in resources if needs_url(r)]
    if args.limit > 0:
        placeholders = placeholders[: args.limit]
    print(f"placeholders to enrich: {len(placeholders)}")

    client = anthropic.Anthropic()
    updates, skipped = {}, []
    for r in placeholders:
        print(f"\n── {r['id']}  {r.get('title','')[:60]}")
        try:
            url = ask_claude(client, args.model, r)
        except Exception as e:
            print(f"  API error: {e}")
            skipped.append(r["id"])
            continue
        if url:
            updates[r["id"]] = url
            print(f"  → {url}")
        else:
            print("  → null (Claude not confident, skipping)")
            skipped.append(r["id"])

    print(f"\n{'=' * 60}")
    print(f"enriched: {len(updates)} | skipped: {len(skipped)} | total placeholders: {len(placeholders)}")

    if args.dry:
        print("DRY RUN — no write.")
        return
    if not updates:
        print("Nothing to write.")
        return

    for r in resources:
        if r["id"] in updates:
            r["url"] = updates[r["id"]]
    RESOURCES.write_text(json.dumps(resources, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {RESOURCES.relative_to(ROOT)}")

    if skipped:
        print(f"\nStill missing URLs for {len(skipped)} entries — consider manual fill:")
        for rid in skipped:
            r = next(r for r in resources if r["id"] == rid)
            print(f"  {rid}  {r.get('title','')}")


if __name__ == "__main__":
    main()
