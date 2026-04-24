# CLAUDE.md

Guidance for Claude Code working in this repo.

## What this is

A **static site** — HTML + CSS + browser-transpiled JSX via `@babel/standalone`. No build step, no package.json, no npm install. React 18.3.1, ReactDOM, and Babel Standalone are loaded from unpkg in `index.html`.

## Conventions

### File structure
- `index.html` — app shell; loads JSON data via `fetch`, then renders React root
- `styles.css` — all styling; uses CSS custom properties for theming; `:root` defines light theme, `html[data-theme="dark"]` overrides for dark
- `data/*.json` — **pure JSON content** (resources, categories, paths, taxonomy). This is the user's primary editing surface.
- `components/*.jsx` — components; each file defines functions and exports them via `window.ComponentName = ComponentName` at the bottom

### Scope sharing
Every `<script type="text/babel">` gets its own scope after transpilation. Components share across files via `window.*`:

```jsx
// components/foo.jsx
function Foo() { /* ... */ }
window.Foo = Foo;

// index.html
<window.Foo />
```

**Do not** use ES modules or `import`/`export` — they won't work with the Babel Standalone setup.

### Style object naming
If you add components with style objects, name them uniquely (`const sidebarStyles = ...`), not `const styles = ...` — globals collide across files.

### Icons
All icons live in `components/icons.jsx` as `window.SIcon.<name>`. Each is an inline SVG with `viewBox` and `stroke="currentColor"` — color and size come from CSS (`font-size` → `1em` square by default).

To add one: append to the `SIcon` object, then reference it from categories/paths/cards as `window.SIcon.yourIcon`.

### Data
Data is loaded asynchronously from `data/*.json` at startup (see `window.__DATA_READY__` in `index.html`). After load, it's exposed on `window.*`:

- `window.ARCH_RESOURCES` — from `data/resources.json`
- `window.ARCH_CATEGORIES` — from `data/categories.json`
- `window.ARCH_PATHS` — from `data/paths.json`
- `window.ARCH_ROADMAP` — from `data/roadmap.json`
- `window.ARCH_DOMAINS`, `window.ARCH_TYPES`, `window.ARCH_LEVELS` — from `data/taxonomy.json`

**Never edit JSON via string-replace in code.** If you need to mutate data, edit the JSON file directly. The JSON files are strict — double quotes, no trailing commas, no comments.

React mounts only after `__DATA_READY__` resolves, so components can assume `window.ARCH_*` is populated on first render.

### Styling
- Palette: warm parchment (`--paper`) + blueprint blue (`--accent: #1a3557`) + brass (`--brass`)
- Type: **Fraunces** (serif, for titles), **Inter** (body), **JetBrains Mono** (labels, counts, badges)
- Light + dark themes via CSS custom properties; `[data-theme="dark"]` on `<html>`
- Spacing and radius tokens on `:root`
- **All-caps + letter-spacing** for microcopy (level badges, category labels, section headers) uses JetBrains Mono

### Interactivity patterns already in place
- `localStorage` keys: `arch-theme`, `arch-saved`, `arch-path`
- Keyboard: `/` focuses the search input; `Esc` closes the detail panel
- Tweaks panel is host-toggled via `postMessage` (see `index.html`)

## Common tasks

### Add a resource
Append an object to the array in `data/resources.json`. Counts in the sidebar recalculate automatically. Run `python3 validate.py` before committing — it checks domain/type/level values against `taxonomy.json`, catches duplicate ids, and warns on soft-rule violations (≥1 Practice per resource, ≤3 domains).

### Bulk-import resources
For large batches, see `RESEARCH_PROMPT.md`. Save research-agent JSON dumps to `data/incoming/<topic>.json`, then `python3 merge.py` to dedupe, validate, auto-assign ids, and archive the input files.

### Resource schema (full)
Every resource supports these fields — anything not applicable should be `null`, not omitted:

| field | notes |
|---|---|
| `id` `type` `title` `author` `year` `level` `domain[]` `tags[]` `url` `blurb` | required |
| `publisher` | for Books/Courses — "O'Reilly", "Pluralsight"… |
| `updated_year` | last update, if different from `year` |
| `language` | default `"English"` |
| `duration` | `"320 pages"`, `"6h video"`, `"12 weeks"`… |
| `price` | `"Free"`, `"$49"`, `"Subscription"`… |
| `cover_url` | optional thumbnail |
| `official` | boolean — marks vendor/author canonical pages |
| `takeaway` | ≤160 chars, starts with a verb — shown in detail panel |
| `prereq` | free-form string or null |
| `status` | `"verified"` · `"pending"` · `"deprecated"` |

### Add a new sidebar section
Append to `data/categories.json`, then add its `id` to one of the `groups` in `components/sidebar.jsx` so it appears in the right group divider.

### Add a new career path
Append to `data/paths.json`. It will automatically show up as a tab on the Career Path Guide and as a pill on the hub's path filter.

### Add a new domain or type
Edit `data/taxonomy.json`. Then reference it from `resources.json` (`type` or `domain[]`) and optionally add a matching entry in `categories.json`.

### Change a color
Edit the CSS custom properties on `:root` (and their `[data-theme="dark"]` counterparts) in `styles.css`. Don't hardcode colors in individual rules.

### Change typography
Swap the Google Fonts link in `index.html` and update `font-family` on `body` / `.serif` / `.mono` in `styles.css`.

## Things that are intentionally not here

- **No build tooling.** If you migrate to Vite/React/TS, move data files to ES modules and drop the `window.*` pattern.
- **No routing library.** Navigation is a `useState` key (`active`). Add `react-router` only if you need real URLs.
- **No backend.** "Submit a Resource" is visual; bookmarks are local-only.
- **No tests.** Add Vitest / Playwright only if it becomes necessary.

## Gotchas

- **The app must be served** — opening `index.html` with `file://` fails because `fetch('data/*.json')` is blocked. Use `python3 -m http.server 5173` or `npx serve .`.
- JSON is strict: double quotes only, no trailing commas, no comments. If you see a "Data load error" overlay on load, it's almost always a JSON syntax issue.
- Editing `styles.css` and not seeing changes? Some servers cache aggressively — try a hard reload, or bump `?v=N` on the stylesheet link in `index.html`.
- Adding a new `<script type="text/babel">` file? Make sure it loads **after** the data-loader script in `index.html`, and that component bodies defer their `window.ARCH_*` reads until render (React only mounts after the fetch resolves).
