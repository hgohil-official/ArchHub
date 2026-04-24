# ArchHub

A curated library of software, solution, and enterprise architecture resources — books, courses, frameworks, patterns, tools, communities, and career paths.

Built as a **static site** (HTML + CSS + browser-React via Babel). No build step, no dependencies to install.

---

## Run locally

Any static server works. From the `ArchHub/` folder:

```bash
# Python (comes with macOS/Linux)
python3 -m http.server 5173

# or Node
npx serve .
```

Then open http://localhost:5173.

> ⚠️ Opening `index.html` directly (`file://…`) will fail — the app `fetch()`es JSON files, and browsers block that on `file://`. Always go through a local server.

---

## Project structure

```
ArchHub/
├── index.html                 # App shell + root React component
├── styles.css                 # All styling (blueprint palette + parchment)
├── data/                      # ← EDIT HERE for content changes (pure JSON)
│   ├── resources.json         # Main resource list
│   ├── categories.json        # Sidebar entries
│   ├── paths.json             # Career paths (5-step guides)
│   ├── roadmap.json           # Roadmap data (reserved)
│   └── taxonomy.json          # Allowed domains / types / levels
├── components/
│   ├── icons.jsx              # window.SIcon — inline SVG icon library
│   ├── sidebar.jsx            # Sidebar, ResourceCard, DetailPanel
│   └── career.jsx             # CareerPath guide + TweaksPanel
├── CLAUDE.md                  # Guidance for Claude Code
└── README.md
```

All JSX is transpiled **in the browser** via `@babel/standalone`. React, ReactDOM, and Babel are loaded from unpkg in `index.html`. Components export to `window.*` so files share scope without a module system. Content lives in `data/*.json` and is fetched at startup.

---

## How to update content

Edit `data/*.json` and refresh the browser. No rebuild, no restart.

Because these are strict JSON files:
- **Double quotes only** around keys and strings (no single quotes)
- **No trailing commas** after the last item in an array or object
- **No comments** — if you need notes, keep them in this README

### Add a resource — `data/resources.json`

Append an object to the top-level array:

```json
{
  "id": "r100",
  "type": "Book",
  "title": "Your Resource Title",
  "author": "Author or Publisher",
  "year": 2026,
  "level": "Intermediate",
  "domain": ["Software", "Cloud"],
  "tags": ["microservices", "resilience"],
  "url": "https://example.com",
  "blurb": "One-sentence description shown on card and detail panel."
}
```

**Field rules** (enforced by the UI, not a schema):

| Field | Value |
|---|---|
| `id` | Unique string. Convention: `r` + number. |
| `type` | One of the values in `taxonomy.json → types` |
| `level` | `Beginner` · `Intermediate` · `Advanced` · `All` |
| `domain` | Array. Each value must appear in `taxonomy.json → domains` |
| `tags` | Array of lowercase strings (free-form) |
| `url` | Destination on click. Use `"#"` as a placeholder. |

**Current taxonomy** (`data/taxonomy.json`):

- **types:** `Book · Framework · Blog · Course · Tool · Podcast · YouTube · Community · Reference · Conference · Kata · GH Repo`
- **domains** (split into two axes — a resource should have ≥1 Practice, plus 0+ Concepts):
  - **Practices:** `Software · Solution · Enterprise · Cloud · Data · Security · AI/ML · Integration`
  - **Concepts:** `System Design · Distributed Systems · Microservices · Event-Driven · DDD · API Design · Design Patterns`
- **levels:** `Beginner · Intermediate · Advanced · All`

To add a new type or domain, edit `taxonomy.json` and then reference it from resources.

### Add a sidebar category — `data/categories.json`

```json
{ "id": "whitepapers", "label": "Whitepapers", "icon": "article",
  "kind": "type", "match": "Whitepaper" }
```

- `kind: "type"` — groups resources by `resource.type`
- `kind: "domain"` — groups resources by `resource.domain[]`
- `kind: "special"` — reserved for `home`, `career-path`, `saved`

**Available icons:** `home, target, book, grad, grid, layers, layout, tool, play, mic, article, users, cloud, database, shield, spark, network, building, bookmark, code, star, trend, chevron, arrow, back, plus, search, close, sun, moon`. To add a new icon, append to `components/icons.jsx`.

### Add a career path — `data/paths.json`

```json
{
  "id": "platform-architect",
  "label": "Platform Architect",
  "icon": "layers",
  "summary": "One-sentence role description.",
  "steps": [
    { "title": "Foundations", "icon": "book", "note": "Italic note above picks.",
      "picks": [
        { "title": "Resource", "desc": "Short description.",
          "tags": ["BOOK", "INTERMEDIATE"] }
      ] }
  ]
}
```

Convention: 5 steps per path, 3–4 picks per step.

---

## Validating & bulk-importing content

The repo ships two small Python scripts (zero deps, stdlib only):

### `validate.py` — lint the data files

```bash
python3 validate.py
```

Reads `data/taxonomy.json` and validates every entry in `resources.json` + `categories.json` against it. Reports duplicate ids, unknown domains/types/levels, missing required fields, and soft-rule warnings (≥1 Practice per resource, ≤3 domains). Exits non-zero on errors — wire into a pre-commit hook if you like.

### `merge.py` — bulk-import research dumps

For scaling past a couple hundred entries, run Perplexity / Gemini Deep Research with the prompt in `RESEARCH_PROMPT.md` (one run per topic). Save each JSON output to `data/incoming/<topic>.json`, then:

```bash
python3 merge.py --dry      # preview what would be added
python3 merge.py            # actually merge
```

The script:
- strips markdown fences and `[1][2]` citation markers
- validates every incoming entry against the taxonomy
- dedupes against existing resources on normalized (title + author)
- assigns sequential ids (`rN`)
- appends to `data/resources.json`
- archives merged input files into `data/incoming/_merged/` with a timestamp

See `RESEARCH_PROMPT.md` for the exact prompt and recommended topic list.

### Quick JSON syntax check only

```bash
python3 -c "import json, sys; [json.load(open(f)) for f in sys.argv[1:]]" data/*.json
```

---

## Features

- **Sidebar navigation** with grouped categories + live counts
- **Hub landing page** — hero, stat counters, career-path filter pills, category grid
- **Category detail pages** — level + path filter chips, resource grid
- **Career Path Guide** — 7 paths, 5-step vertical timeline per path
- **Resource detail panel** — side drawer with meta, tags, open/save
- **Global search** — `/` focuses the search box
- **Bookmarks** and **dark mode** — persisted in `localStorage`
- **Tweaks panel** — host-toggleable (accent color, density)

---

## Deploying to Vercel

Static site, zero config.

1. [vercel.com/new](https://vercel.com/new) → drag the `ArchHub` folder in. Done.
2. Or connect a GitHub repo. Framework preset: **Other**. Build command: *empty*. Output directory: `./`.

`vercel.json` disables CSS/JS caching so content edits go live instantly.

---

## Things you may want to do next

- Wire the "Submit a Resource" pill to a real form (GitHub PR / Airtable / mailto).
- Persist filters in the URL so shared links land on the same view.
- Add logos/images to resources.
- Migrate to Vite + TS if the dataset grows past a few hundred entries.

See `CLAUDE.md` for conventions Claude Code should follow.
