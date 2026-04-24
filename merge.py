#!/usr/bin/env python3
"""Merge research-agent JSON dumps from data/incoming/ into data/resources.json.

Workflow:
  1. Run your research prompt in Perplexity / Gemini Deep Research.
  2. Save the JSON array output as data/incoming/<topic>.json (e.g. microservices.json).
  3. Run:  python3 merge.py
     Script will:
       - strip markdown fences and stray leading/trailing prose
       - validate every incoming entry against data/taxonomy.json
       - dedupe against existing resources on normalized (title + author)
       - assign sequential IDs (rN)
       - append to data/resources.json
       - archive merged input to data/incoming/_merged/<topic>.json
  4. Review the diff, commit.

Dry-run:  python3 merge.py --dry
"""
import json, sys, re, pathlib, datetime, unicodedata

ROOT = pathlib.Path(__file__).parent
DATA = ROOT / "data"
INCOMING = DATA / "incoming"
ARCHIVE = INCOMING / "_merged"

DRY = "--dry" in sys.argv

def norm(s):
    if not s: return ""
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def norm_url(u):
    if not u: return ""
    u = u.strip().lower()
    u = re.sub(r"^https?://(www\.)?", "", u)
    u = re.sub(r"[?#].*$", "", u)
    return u.rstrip("/")

def strip_prose(txt):
    # strip ```json fences
    txt = re.sub(r"^\s*```(?:json)?\s*", "", txt)
    txt = re.sub(r"\s*```\s*$", "", txt)
    # find first '[' and last ']' — gemini sometimes prepends explanation
    i, j = txt.find("["), txt.rfind("]")
    if i == -1 or j == -1: return txt
    return txt[i:j+1]

def strip_citations(obj):
    """Remove [1], [2] style citation markers Perplexity sometimes injects."""
    if isinstance(obj, str):
        return re.sub(r"\s*\[\d+\](?:\[\d+\])*", "", obj).strip()
    if isinstance(obj, list):
        return [strip_citations(x) for x in obj]
    if isinstance(obj, dict):
        return {k: strip_citations(v) for k, v in obj.items()}
    return obj

def load_json(p):
    with p.open() as f: return json.load(f)

def main():
    if not INCOMING.exists():
        print(f"No {INCOMING} folder — nothing to merge.")
        return
    tax = load_json(DATA / "taxonomy.json")
    practices = set(tax["domains"]["practices"])
    concepts = set(tax["domains"]["concepts"])
    all_domains = practices | concepts
    types = set(tax["types"])
    levels = set(tax["levels"])

    resources = load_json(DATA / "resources.json")
    existing_keys = {(norm(r["title"]), norm(r.get("author",""))): r["id"] for r in resources}
    existing_urls = {norm_url(r.get("url","")): r["id"] for r in resources if r.get("url")}
    existing_ids  = {r["id"] for r in resources}
    max_id = max((int(r["id"][1:]) for r in resources if r["id"].startswith("r") and r["id"][1:].isdigit()), default=0)

    added = 0
    skipped_dupe = 0
    skipped_invalid = 0
    id_collisions = 0
    incoming_files = sorted([p for p in INCOMING.glob("*.json") if p.name != "_merged"])

    for path in incoming_files:
        print(f"\n── {path.name} ──")
        raw = path.read_text()
        try:
            entries = json.loads(strip_prose(raw))
        except json.JSONDecodeError as e:
            print(f"  JSON parse error: {e} — skipping file")
            continue
        entries = strip_citations(entries)

        for e in entries:
            title = e.get("title","").strip()
            author = e.get("author","").strip()
            url = (e.get("url") or "").strip()
            key = (norm(title), norm(author))
            url_key = norm_url(url)
            incoming_id = (e.get("id") or "").strip()

            if not title:
                print(f"  skip (no title)"); skipped_invalid += 1; continue
            # content-based dedupe: same (title, author) OR same canonical URL = same resource
            if key in existing_keys:
                print(f"  dup  (title+author matches {existing_keys[key]})  {title} — {author}"); skipped_dupe += 1; continue
            if url_key and url_key in existing_urls:
                print(f"  dup  (url matches {existing_urls[url_key]})  {title} — {url}"); skipped_dupe += 1; continue
            # validate
            if e.get("type") not in types:
                print(f"  invalid type '{e.get('type')}' — {title}"); skipped_invalid += 1; continue
            if e.get("level") not in levels:
                print(f"  invalid level '{e.get('level')}' — {title}"); skipped_invalid += 1; continue
            doms = e.get("domain") or []
            if not isinstance(doms, list) or not doms:
                print(f"  no domain — {title}"); skipped_invalid += 1; continue
            bad = [d for d in doms if d not in all_domains]
            if bad:
                print(f"  unknown domain(s) {bad} — {title}"); skipped_invalid += 1; continue
            if not any(d in practices for d in doms):
                print(f"  no practice — {title}"); skipped_invalid += 1; continue

            # id handling: resource passed content-dedupe, so it IS new.
            # If the incoming id collides with an existing id, reassign (different resources must not share an id).
            if incoming_id and incoming_id in existing_ids:
                max_id += 1
                new_id = f"r{max_id}"
                print(f"  id collision: incoming id '{incoming_id}' already used by a different resource → reassigning to '{new_id}'")
                e["id"] = new_id
                id_collisions += 1
            else:
                max_id += 1
                e["id"] = f"r{max_id}"
            # default missing new-schema fields
            for k in ("publisher","updated_year","language","duration","price","cover_url","official","takeaway","prereq","status"):
                e.setdefault(k, None)
            if not e.get("language"): e["language"] = "English"
            resources.append(e)
            existing_keys[key] = e["id"]
            if url_key: existing_urls[url_key] = e["id"]
            existing_ids.add(e["id"])
            added += 1
            print(f"  ADD  {e['id']}  {title}")

    print(f"\n{'='*60}")
    print(f"added: {added} | duplicates: {skipped_dupe} | invalid: {skipped_invalid} | id-collisions reassigned: {id_collisions}")
    if DRY:
        print("DRY RUN — no files written.")
        return
    if added == 0:
        print("Nothing to write.")
        return

    # Write back
    (DATA / "resources.json").write_text(json.dumps(resources, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote data/resources.json ({len(resources)} entries total)")

    # Archive processed input
    ARCHIVE.mkdir(exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    for path in incoming_files:
        dest = ARCHIVE / f"{stamp}_{path.name}"
        path.rename(dest)
        print(f"archived → {dest.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
