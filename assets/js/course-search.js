// Read the course inventory only when a learner opens search.
(() => {
  const panel = document.getElementById('library-search');
  const form = panel.querySelector('form');
  const input = form.elements.q;
  const chapter = form.elements.chapter;
  const status = panel.querySelector('[role="status"]');
  const results = panel.querySelector('.library-results');
  const manifestURL = new URL(panel.dataset.manifest, document.baseURI);
  const normalize = value => value.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  let records = [];
  let loading = false;

  function render() {
    const query = normalize(input.value.trim());
    const words = query.split(/\s+/).filter(Boolean);
    results.replaceChildren();
    if (!query && !chapter.value) {
      status.textContent = `Search ${records.length} course steps. Enter words or choose a chapter.`;
      return;
    }

    const matches = records.filter(record =>
      (!chapter.value || chapter.value === record.chapter) &&
      words.every(word => record.searchText.includes(word))
    );
    // Keep the curriculum order, with an exact lesson ID first.
    const exact = matches.findIndex(record => record.id === query);
    if (exact > 0) matches.unshift(matches.splice(exact, 1)[0]);
    status.textContent = matches.length
      ? `${matches.length} ${matches.length === 1 ? 'match' : 'matches'}.${matches.length > 20 ? ' Showing the first 20. Add words to narrow the results.' : ''}`
      : 'No matches. Try fewer words or choose another chapter.';
    for (const record of matches.slice(0, 20)) {
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = record.url;
      link.textContent = `${record.id} · ${record.title}`;
      const metadata = document.createElement('p');
      metadata.className = 'search-result-meta';
      metadata.textContent = `${record.chapterLabel} · ${record.role}`;
      const objective = document.createElement('p');
      objective.textContent = record.objective;
      item.append(link, metadata, objective);
      results.append(item);
    }
  }

  async function load() {
    if (!panel.open || loading || !form.hidden) return;
    loading = true;
    status.textContent = 'Loading course index…';
    try {
      const response = await fetch(manifestURL);
      if (!response.ok) throw new Error('Course index unavailable');
      const {nodes} = await response.json();
      const chapters = new Map(nodes.filter(node => node.role === 'chapter').map(node =>
        [node.id, `Chapter ${node.id.padStart(2, '0')} · ${node.title}`]
      ));
      records = nodes.filter(node => node.path).sort((a, b) => a.default_path_order - b.default_path_order).map(node => {
        const chapterID = node.id.split('.')[0];
        const chapterLabel = chapters.get(chapterID);
        const path = node.path.replace(/(^|\/)README\.md$/, '$1').replace(/\.md$/, '.html');
        const url = new URL(path, manifestURL);
        url.hash = node.anchor;
        return {
          id: node.id, title: node.title, objective: node.objective, role: node.role,
          chapter: chapterID, chapterLabel, url,
          searchText: normalize([node.id, node.title, node.objective, node.path, chapterLabel].join(' '))
        };
      });
      for (const [id, label] of chapters) chapter.add(new Option(label, id));
      form.hidden = false;
      render();
    } catch {
      status.textContent = 'Search could not load. Use the course index below, or reopen search to retry.';
    } finally {
      loading = false;
    }
  }

  input.addEventListener('input', render);
  chapter.addEventListener('change', render);
  form.addEventListener('submit', event => { event.preventDefault(); render(); });
  form.addEventListener('reset', event => {
    event.preventDefault();
    input.value = '';
    chapter.value = '';
    render();
    input.focus();
  });
  panel.addEventListener('toggle', load);
  function openFromHash() {
    if (location.hash === '#library-search') panel.open = true;
  }
  window.addEventListener('hashchange', openFromHash);
  document.querySelector('.primary-nav a[href="#library-search"]').addEventListener('click', () => {
    panel.open = true;
    if (!form.hidden) input.focus();
  });
  openFromHash();
})();
