# Research Prompt — Software Architecture Resources

Paste-ready prompt for Perplexity Deep Research or Gemini Deep Research. Run it **once per topic**. Recommended topics:

**Concepts (7):** System Design · Distributed Systems · Microservices · Event-Driven Architecture · Domain-Driven Design · API Design · Design Patterns

**Practices (8):** Software Architecture · Solution Architecture · Enterprise Architecture · Cloud Architecture · Data Architecture · Security Architecture · AI/ML Architecture · Integration Architecture

**Formats (3 special runs):** Conferences · Katas · GitHub Repos

Total: 18 runs → 270-430 curated entries.

---

## The prompt

Replace `{{TOPIC}}` before running.

```
ROLE
You are a senior software / solution architect compiling a curated resource list for an open directory of software-architecture learning materials.

OBJECTIVE
Return a JSON array of high-quality resources for the topic: **{{TOPIC}}**.

Target size: 15–25 entries.
Balance across formats: at least one Book, one Course, one Reference, one YouTube/video, one Blog/Newsletter (include at least one Substack and/or Medium publication where a strong one exists for the topic), one GH Repo. Include Conferences and Katas where they exist.

OUTPUT FORMAT
Return ONLY a JSON array. No prose, no markdown fences, no commentary. Each entry must match this schema exactly.

Strict JSON rules:
- All JSON values must be on a single line. Never insert line breaks inside string values, including URLs — a URL must not wrap across two lines.
- The `type` field is separate from `domain[]`. Do NOT repeat the type value (e.g. "Book", "Course", "GH Repo") inside the `domain` array. `domain[]` contains only values from the controlled taxonomy below.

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
  "domain": ["array of values from the controlled list below — min 1 Practice, soft-cap 3 total"],
  "tags": ["lowercase free-form keywords, 1–5 items"],
  "duration": "string or null (e.g. '320 pages', '6h video', '12 weeks')",
  "price": "string or null (e.g. 'Free', '$49', 'Subscription')",
  "url": "canonical publisher URL — no affiliate params, no Amazon unless no alternative",
  "cover_url": null,
  "official": boolean,
  "blurb": "string ≤200 chars, declarative, no marketing language",
  "takeaway": "string ≤160 chars, starts with a verb or 'How to…', focused on what the learner gains",
  "prereq": "string or null",
  "status": "verified"
}

CONTROLLED TAXONOMY (domain values only)

Practices (pick ≥1 per entry):
  Software, Solution, Enterprise, Cloud, Data, Security, AI/ML, Integration

Concepts (pick 0+ per entry):
  System Design, Distributed Systems, Microservices, Event-Driven, DDD, API Design, Design Patterns

Types (pick exactly one):
  Book, Framework, Blog, Course, Tool, Podcast, YouTube, Community, Reference, Conference, Kata, GH Repo

Note on "GH Repo": reserve this for substantive GitHub repositories that are themselves the learning resource — awesome-lists, curated roadmaps, reference implementations, worked examples, open-source architecture-decision logs, or definitive sample codebases (e.g. "donnemartin/system-design-primer", "mehdihadeli/awesome-software-architecture"). Do NOT use it for tool repos whose primary value is the running product — those are type "Tool".

Note on "Blog": this type covers ongoing blogs AND newsletters — including Substack publications (e.g. "ByteByteGo", "The Pragmatic Engineer", "High Scalability"), Medium publications (e.g. "Netflix TechBlog", "Better Programming", "ITNEXT"), and self-hosted author blogs (e.g. martinfowler.com, highscalability.com). For Substack set `publisher` to "Substack" and `url` to the publication's root (e.g. "https://bytebytego.substack.com"). For Medium publications set `publisher` to "Medium" and `url` to the publication page (e.g. "https://netflixtechblog.com" or "https://medium.com/netflix-techblog"). `author` is the person or org behind the publication, not the platform. Prefer publications with a regular cadence (≥1 post/month) and an established back catalog; skip one-person Medium accounts with a handful of posts.

QUALITY RULES
1. Canonical URL only. Strip ?utm_*, ?tag=, ?gclid, and all tracking params. Prefer publisher's page over retailers. Amazon is a last resort.
2. No duplicates. If a book has multiple editions, return the most recent widely-available one.
3. No broken links. If you cannot verify the URL resolves today, exclude the entry.
4. No AI-generated content farms. If the primary search result is an LLM listicle, skip.
5. Must be substantive. Exclude one-off blog posts; prefer ongoing blogs, channels, series.
6. Diversity. Do not stack 5 books from the same author or 5 courses from the same platform. Mix voices.
7. Global. Include non-US authors and non-English originals (with English availability noted) where they meet the bar.
8. Recency bias for fast-moving Concepts (LLM apps, cloud, microservices): prefer resources published or refreshed in the last 5 years unless the title is a canonical classic (GoF, DDD, PoEAA, EIP).
9. level: be honest. "Designing Data-Intensive Applications" is Advanced despite its accessibility; a 1-hour intro YouTube explainer is Beginner.
10. takeaway must be specific. Bad: "Learn microservices." Good: "Decompose a monolith using bounded contexts and the Strangler Fig pattern."

ANTI-PATTERNS (do not return)
- Generic "Top 10 … 2024" listicles.
- Paywalled course bundles where the course is not the primary value.
- Personal blogs with <5 posts or last updated >3 years ago (unless canonical like Fielding's REST dissertation page).
- Substack/Medium newsletters that are dormant (no post in the last 6 months) or behind a full paywall with no free archive.
- Individual Medium/Substack posts — return the publication, not a single article.
- LinkedIn learning paths without a clear instructor.
- Tool marketing pages dressed as tutorials.

TOPIC FOR THIS RUN
**{{TOPIC}}**

When TOPIC is a Concept (e.g. "Event-Driven Architecture"), return resources that teach or demonstrate that concept.
When TOPIC is a Practice (e.g. "Cloud Architecture"), return resources that shape someone in that career.
When TOPIC is a format like "Conferences", "Katas", or "GitHub Repos", return the top venues / exercise collections / repositories globally in software architecture.

BEGIN.
```

---

## After the research runs

1. Save each output as `data/incoming/<slug>.json` (e.g. `microservices.json`, `conferences.json`).
2. `python3 validate.py` — confirms existing data is clean before merging.
3. `python3 merge.py --dry` — preview additions.
4. `python3 merge.py` — actually merge and archive inputs.
5. Manually spot-check ~20% of the new entries (URLs, blurbs) and refine in `data/resources.json`.
6. Commit.
