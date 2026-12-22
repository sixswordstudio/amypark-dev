(() => {
  const saved = localStorage.getItem('kb-theme');
  if (saved === 'dark' || (!saved && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    document.documentElement.setAttribute('data-theme', 'dark');
  }
  const themeBtn = document.getElementById('theme-toggle');
  const syncThemeLabel = () => {
    if (!themeBtn) return;
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    themeBtn.textContent = dark ? 'Light' : 'Dark';
  };
  syncThemeLabel();
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('kb-theme', next);
      syncThemeLabel();
    });
  }

  const menuBtn = document.getElementById('menu-toggle');
  const sidebar = document.getElementById('kb-sidebar');
  if (menuBtn && sidebar) {
    menuBtn.setAttribute('aria-controls', sidebar.id);
    menuBtn.setAttribute('aria-expanded', 'false');
    menuBtn.addEventListener('click', () => {
      const open = sidebar.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });

    const pathKey = (link) => link.pathname.replace(/\/$/, '');
    const sidebarPaths = new Set([...sidebar.querySelectorAll('a')].map(pathKey));
    const mobileNav = document.createElement('nav');
    mobileNav.className = 'mobile-site-nav';
    mobileNav.setAttribute('aria-label', 'More on amypark.dev');
    const label = document.createElement('div');
    label.className = 'sidebar-eyebrow';
    label.textContent = 'amypark.dev';
    mobileNav.append(label);
    for (const link of document.querySelectorAll('.primary-nav a')) {
      if (sidebarPaths.has(pathKey(link))) continue;
      const item = link.cloneNode(true);
      item.classList.add('sidebar-home');
      mobileNav.append(item);
    }
    if (mobileNav.children.length > 1) sidebar.prepend(mobileNav);
  }

  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const code = btn.closest('.code-block')?.querySelector('pre code')?.textContent || '';
      navigator.clipboard?.writeText(code).then(() => {
        const prev = btn.textContent;
        btn.textContent = 'Copied';
        setTimeout(() => { btn.textContent = prev; }, 1400);
      });
    });
  });

  const backdrop = document.getElementById('search-backdrop');
  const input = document.getElementById('search-input');
  const resultsEl = document.getElementById('search-results');
  const trigger = document.getElementById('search-trigger');
  let searchData = null;

  async function ensureSearchData() {
    if (searchData) return searchData;
    const base = document.documentElement.dataset.basePath || '/KnowledgeBase/Programming';
    const res = await fetch(`${base}/assets/search-index.json`);
    searchData = await res.json();
    return searchData;
  }

  function openSearch() {
    if (!backdrop) return;
    backdrop.classList.add('open');
    input?.focus();
    ensureSearchData().then(() => renderResults(input?.value || ''));
  }
  function closeSearch() {
    backdrop?.classList.remove('open');
  }

  trigger?.addEventListener('click', openSearch);
  backdrop?.addEventListener('click', (e) => {
    if (e.target === backdrop) closeSearch();
  });
  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    } else if (e.key === '/' && document.activeElement?.tagName !== 'INPUT' && document.activeElement?.tagName !== 'TEXTAREA') {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape') {
      closeSearch();
    }
  });

  function renderResults(query) {
    if (!resultsEl || !searchData) return;
    const q = query.trim().toLowerCase();
    if (!q) {
      resultsEl.innerHTML = `<div class="search-empty">Type to search ${searchData.length} programming concepts, code patterns, and domains…</div>`;
      return;
    }
    const tokens = q.split(/\s+/).filter(Boolean);
    const scored = [];
    for (const item of searchData) {
      const hayTitle = item.title.toLowerCase();
      const hayDomain = `${item.topic} ${item.domain} ${(item.tags || []).join(' ')}`.toLowerCase();
      const hayBody = `${(item.headings || []).join(' ')} ${item.summary || ''} ${item.excerpt || ''}`.toLowerCase();
      let score = 0;
      let ok = true;
      for (const t of tokens) {
        if (hayTitle.includes(t)) score += 10;
        else if (hayDomain.includes(t)) score += 5;
        else if (hayBody.includes(t)) score += 2;
        else { ok = false; break; }
      }
      if (ok) scored.push({ item, score });
    }
    scored.sort((a, b) => b.score - a.score);
    const top = scored.slice(0, 18);
    if (!top.length) {
      resultsEl.innerHTML = `<div class="search-empty">No matching concepts for “${query.replace(/</g, '&lt;')}”.</div>`;
      return;
    }
    resultsEl.innerHTML = top.map(({ item }) => {
      const href = item.url.endsWith('/') ? item.url : `${item.url}/`;
      const desc = (item.summary || item.excerpt || '').slice(0, 130);
      return `<a class="search-item" href="${href}">
        <div><span class="search-item-title">${item.title}</span><span class="search-item-meta">${item.topic} · ${item.domain}</span></div>
        <div class="search-item-desc">${desc}</div>
      </a>`;
    }).join('');
  }

  input?.addEventListener('input', (e) => renderResults(e.target.value));

  const svg = document.getElementById('local-graph-svg');
  if (svg && window.__KB_LOCAL_GRAPH__) {
    const data = window.__KB_LOCAL_GRAPH__;
    const cx = 112, cy = 105, r = 74;
    const neighbors = [];
    const seen = new Set();
    for (const o of (data.outbound || []).slice(0, 8)) {
      if (!seen.has(o.url)) { seen.add(o.url); neighbors.push({ ...o, kind: 'out' }); }
    }
    for (const b of (data.backlinks || []).slice(0, 8)) {
      if (!seen.has(b.url)) { seen.add(b.url); neighbors.push({ ...b, kind: 'in' }); }
    }
    const maxNodes = neighbors.slice(0, 12);
    const parts = [];
    maxNodes.forEach((node, idx) => {
      const angle = (2 * Math.PI * idx) / Math.max(maxNodes.length, 1) - Math.PI / 2;
      const nx = cx + r * Math.cos(angle);
      const ny = cy + r * Math.sin(angle);
      const href = node.url.endsWith('/') ? node.url : `${node.url}/`;
      const color = node.kind === 'out' ? 'var(--accent)' : 'var(--ink-muted)';
      parts.push(`<line x1="${cx}" y1="${cy}" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" stroke="var(--border)" stroke-width="1.2" />`);
      parts.push(`<a href="${href}"><title>${node.title.replace(/"/g, '&quot;')}</title><circle cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="5" fill="${color}" /></a>`);
    });
    parts.push(`<circle cx="${cx}" cy="${cy}" r="7" fill="var(--ink)" /><title>${(data.title || '').replace(/"/g, '&quot;')}</title>`);
    svg.innerHTML = parts.join('');
  }
})();
