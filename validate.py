#!/usr/bin/env python3
"""Validate data/*.json against data/taxonomy.json.

Checks:
  - data/resources.json  : full schema + id/content/url uniqueness
  - data/categories.json : category→taxonomy references
  - data/incoming/*.json : schema + dedupe against resources.json
                           (incoming ids may be empty or non-'rN' — they get
                           reassigned by merge.py, so id format is not enforced
                           here; we only flag WITHIN-FILE duplicate ids.)

Usage:  python3 validate.py
Exits non-zero on any violation so you can wire it into a pre-commit hook.
"""
import json, re, sys, pathlib, unicodedata

ROOT = pathlib.Path(__file__).parent / "data"
INCOMING = ROOT / "incoming"

def load(name):
    with (ROOT / name).open() as f:
        return json.load(f)

def norm_str(s):
    if not s: return ""
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def norm_url(u):
    """Normalize for dedupe: strip scheme/www and tracking params, but KEEP identity params
    like ?list= (YouTube playlists), ?v= (videos), ?id= (generic), otherwise distinct
    resources collapse together."""
    if not u: return ""
    u = u.strip().lower()
    u = re.sub(r"^https?://(www\.)?", "", u)
    u = u.split("#", 1)[0]  # drop fragment
    # strip only known tracking params from query string, keep the rest
    if "?" in u:
        path, qs = u.split("?", 1)
        kept = [kv for kv in qs.split("&")
                if kv and not re.match(r"^(utm_[^=]+|gclid|fbclid|ref|tag|mc_[^=]+|_hsenc|_hsmi)=", kv)]
        u = path + ("?" + "&".join(sorted(kept)) if kept else "")
    return u.rstrip("/")

def strip_prose(txt):
    """Mirror merge.py: strip ```json fences and any pre/post prose around the JSON array."""
    txt = re.sub(r"^\s*```(?:json)?\s*", "", txt)
    txt = re.sub(r"\s*```\s*$", "", txt)
    i, j = txt.find("["), txt.rfind("]")
    if i == -1 or j == -1: return txt
    return txt[i:j+1]

def strip_citations(obj):
    if isinstance(obj, str):
        return re.sub(r"\s*\[\d+\](?:\[\d+\])*", "", obj).strip()
    if isinstance(obj, list):
        return [strip_citations(x) for x in obj]
    if isinstance(obj, dict):
        return {k: strip_citations(v) for k, v in obj.items()}
    return obj

def main():
    tax = load("taxonomy.json")
    practices = set(tax["domains"]["practices"])
    concepts = set(tax["domains"]["concepts"])
    all_domains = practices | concepts
    types = set(tax["types"])
    levels = set(tax["levels"])

    errors = []
    warnings = []

    # resources.json
    resources = load("resources.json")
    seen_ids = set()
    seen_title_author = {}
    seen_urls = {}

    for i, r in enumerate(resources):
        where = f"resources[{i}] id={r.get('id','?')}"
        if not r.get("id"):          errors.append(f"{where}: missing id")
        elif r["id"] in seen_ids:    errors.append(f"{where}: duplicate id '{r['id']}' — ids must be unique even if resources differ")
        else:                        seen_ids.add(r["id"])

        ta_key = (norm_str(r.get("title","")), norm_str(r.get("author","")))
        if ta_key != ("","") and ta_key in seen_title_author:
            errors.append(f"{where}: duplicate resource — same (title, author) as id={seen_title_author[ta_key]}")
        else:
            seen_title_author[ta_key] = r.get("id","?")

        url_key = norm_url(r.get("url",""))
        if url_key and url_key in seen_urls:
            warnings.append(f"{where}: duplicate url — same canonical URL as id={seen_urls[url_key]}")
        elif url_key:
            seen_urls[url_key] = r.get("id","?")
        if r.get("type") not in types:
            errors.append(f"{where}: invalid type '{r.get('type')}' (allowed: {sorted(types)})")
        if r.get("level") not in levels:
            errors.append(f"{where}: invalid level '{r.get('level')}'")
        doms = r.get("domain") or []
        if not isinstance(doms, list) or not doms:
            errors.append(f"{where}: domain must be non-empty array")
        else:
            bad = [d for d in doms if d not in all_domains]
            if bad:
                errors.append(f"{where}: unknown domain(s) {bad}")
            if not any(d in practices for d in doms):
                warnings.append(f"{where}: no Practice in domain (soft rule: ≥1 practice per resource)")
            if len(doms) > 3:
                warnings.append(f"{where}: {len(doms)} domain values (soft cap: 3)")
        for f in ("title", "author", "blurb"):
            if not r.get(f):
                errors.append(f"{where}: missing {f}")

    # categories.json
    cats = load("categories.json")
    for i, c in enumerate(cats):
        where = f"categories[{i}] id={c.get('id','?')}"
        if c.get("kind") == "type" and c.get("match") not in types:
            errors.append(f"{where}: category match '{c.get('match')}' is not a valid type")
        if c.get("kind") == "domain" and c.get("match") not in all_domains:
            errors.append(f"{where}: category match '{c.get('match')}' is not a valid domain")
        if c.get("group") not in {"top","format","practice","concept","bottom"}:
            warnings.append(f"{where}: group '{c.get('group')}' not in known set")

    # data/incoming/*.json — research-agent dumps pending merge
    incoming_files = []
    incoming_count = 0
    if INCOMING.exists():
        # glob handles spaces, hyphens, mixed case; skip _merged/ archive and non-json files
        incoming_files = sorted(p for p in INCOMING.glob("*.json") if p.parent.name == "incoming")
        for path in incoming_files:
            fname = path.name
            raw = path.read_text(encoding="utf-8")
            try:
                entries = json.loads(strip_prose(raw))
            except json.JSONDecodeError as ex:
                errors.append(f"incoming/{fname}: JSON parse error — {ex}")
                continue
            if not isinstance(entries, list):
                errors.append(f"incoming/{fname}: top-level must be a JSON array")
                continue
            entries = strip_citations(entries)
            file_ids = {}  # id → first index, to catch within-file duplicates
            for i, e in enumerate(entries):
                where = f"incoming/{fname}[{i}] id={e.get('id','?')}"
                if not isinstance(e, dict):
                    errors.append(f"{where}: entry is not an object"); continue
                # id: allow empty (merge.py assigns), but flag within-file duplicates
                iid = (e.get("id") or "").strip()
                if iid:
                    if iid in file_ids:
                        errors.append(f"{where}: duplicate id within file (first seen at index {file_ids[iid]})")
                    else:
                        file_ids[iid] = i
                # required content fields
                for f in ("title", "author", "blurb"):
                    if not e.get(f):
                        errors.append(f"{where}: missing {f}")
                # type / level / domain — same rules as resources.json
                if e.get("type") not in types:
                    errors.append(f"{where}: invalid type '{e.get('type')}' (allowed: {sorted(types)})")
                if e.get("level") not in levels:
                    errors.append(f"{where}: invalid level '{e.get('level')}'")
                doms = e.get("domain") or []
                if not isinstance(doms, list) or not doms:
                    errors.append(f"{where}: domain must be non-empty array")
                else:
                    bad = [d for d in doms if d not in all_domains]
                    if bad:
                        errors.append(f"{where}: unknown domain(s) {bad}")
                    if not any(d in practices for d in doms):
                        warnings.append(f"{where}: no Practice in domain (soft rule: ≥1 practice per resource)")
                    if len(doms) > 3:
                        warnings.append(f"{where}: {len(doms)} domain values (soft cap: 3)")
                # dedupe vs existing resources.json — these will be skipped by merge.py
                ta_key = (norm_str(e.get("title","")), norm_str(e.get("author","")))
                if ta_key != ("","") and ta_key in seen_title_author:
                    warnings.append(f"{where}: already in resources.json as id={seen_title_author[ta_key]} (merge.py will skip)")
                url_key = norm_url(e.get("url",""))
                if url_key and url_key in seen_urls:
                    warnings.append(f"{where}: url already in resources.json as id={seen_urls[url_key]} (merge.py will skip)")
            incoming_count += len(entries)

    # print report
    for w in warnings: print(f"  warn  {w}")
    for e in errors:   print(f"  FAIL  {e}")
    print()
    print(f"resources: {len(resources)} | categories: {len(cats)} | incoming: {incoming_count} across {len(incoming_files)} file(s)")
    print(f"errors: {len(errors)} | warnings: {len(warnings)}")
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()
