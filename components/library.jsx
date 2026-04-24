// Library — renders Templates and Prompt Library indexes + markdown detail views.
// Uses the `marked` library loaded via unpkg in index.html.
function Library({ kind, items, onBack }) {
  const [selected, setSelected] = React.useState(null);
  const [content, setContent] = React.useState('');
  const [loading, setLoading] = React.useState(false);
  const [error, setError] = React.useState(null);
  const [query, setQuery] = React.useState('');

  const isTemplates = kind === 'templates';
  const heroTitle = isTemplates ? 'Templates' : 'Prompt Library';
  const heroSub = isTemplates
    ? 'Gold-standard templates for every artifact an architect produces — SADs, ADRs, NFRs, ARB packs, diagrams, runbooks, and more.'
    : 'Structured prompts for AI assistants — requirements elicitation, design, documentation, review, diagramming, and specialist analysis.';
  const childLabel = isTemplates ? 'templates' : 'prompts';

  const filtered = React.useMemo(() => {
    if (!query.trim()) return items;
    const q = query.toLowerCase();
    return items.filter(it =>
      it.title.toLowerCase().includes(q) ||
      (it.description || '').toLowerCase().includes(q) ||
      (it.framework || '').toLowerCase().includes(q) ||
      (it.code || '').toLowerCase().includes(q)
    );
  }, [query, items]);

  const openItem = async (item) => {
    setSelected(item);
    setContent('');
    setError(null);
    setLoading(true);
    try {
      const res = await fetch(item.file, { cache: 'no-store' });
      if (!res.ok) throw new Error(`Failed to load ${item.file}: ${res.status}`);
      const text = await res.text();
      setContent(text);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const closeItem = () => {
    setSelected(null);
    setContent('');
    setError(null);
  };

  // Render markdown to HTML (marked is loaded globally). Fallback to preformatted text.
  const rendered = React.useMemo(() => {
    if (!content) return '';
    if (typeof window.marked?.parse === 'function') {
      try { return window.marked.parse(content, { gfm: true, breaks: false }); }
      catch { return null; }
    }
    return null;
  }, [content]);

  if (selected) {
    const childCount = (selected.artifacts || selected.prompts || []).length;
    return (
      <div className="lib-detail cat-detail">
        <div className="cat-head">
          <button className="back" onClick={closeItem}>{window.SIcon.back} Back to {heroTitle}</button>
          <h2>{selected.code} — {selected.title}</h2>
          <span className="type-pill">{childCount} {childLabel}</span>
        </div>
        <div className="lib-meta">
          {selected.framework && <div className="lib-meta-row"><span className="k">Framework</span><span className="v">{selected.framework}</span></div>}
          {selected.audience && <div className="lib-meta-row"><span className="k">Audience</span><span className="v">{selected.audience}</span></div>}
          {selected.whenToUse && <div className="lib-meta-row"><span className="k">When to use</span><span className="v">{selected.whenToUse}</span></div>}
        </div>
        {loading && <div className="empty"><div className="mono-line">// LOADING…</div></div>}
        {error && <div className="empty"><div className="mono-line">// LOAD ERROR</div><p>{error}</p></div>}
        {!loading && !error && (
          rendered != null
            ? <article className="lib-markdown" dangerouslySetInnerHTML={{ __html: rendered }} />
            : <pre className="lib-markdown-pre">{content}</pre>
        )}
      </div>
    );
  }

  return (
    <div className="cat-detail">
      <div className="hub-hero">
        <h1>{heroTitle}</h1>
        <p>{heroSub}</p>
        <div className="hub-stats">
          <div className="hub-stat">
            <div className="n">{items.length}</div>
            <div className="l">Categories</div>
          </div>
          <div className="hub-stat">
            <div className="n">{items.reduce((sum, it) => sum + ((it.artifacts || it.prompts || []).length), 0)}</div>
            <div className="l">{isTemplates ? 'Templates' : 'Prompts'}</div>
          </div>
        </div>
      </div>

      <div className="lib-search">
        <div className="search">
          {window.SIcon.search}
          <input
            placeholder={`Search ${heroTitle.toLowerCase()}…`}
            value={query}
            onChange={e => setQuery(e.target.value)}
          />
        </div>
      </div>

      <div className="lib-grid">
        {filtered.length === 0 ? (
          <div className="empty"><div className="mono-line">// NO MATCHES</div><p>Try a different term.</p></div>
        ) : filtered.map(it => {
          const children = it.artifacts || it.prompts || [];
          return (
            <button key={it.id} className="lib-card" onClick={() => openItem(it)}>
              <div className="lib-card-head">
                <span className="c-icon">{window.SIcon[it.icon] || null}</span>
                <span className="lib-code">{it.code}</span>
              </div>
              <div className="lib-title">{it.title}</div>
              <div className="lib-desc">{it.description}</div>
              {it.framework && <div className="lib-framework">{it.framework}</div>}
              <div className="lib-foot">
                <span className="lib-count">{children.length} {childLabel}</span>
                <span className="lib-open">Open →</span>
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}

window.Library = Library;
