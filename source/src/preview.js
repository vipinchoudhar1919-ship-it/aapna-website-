// Preview only: shows every page of the site from one document, using #page-name addresses.
(() => {
  const main = document.getElementById('main'); let pages, now = 'home';
  const slug = p => p.split('#')[0].replace(/^\/|\/$/g, '').replace(/\//g, '-') || 'home';
  const fix = () => document.querySelectorAll('a[href^="/"]').forEach(a => { a.dataset.to = a.getAttribute('href'); a.setAttribute('href', '#' + slug(a.dataset.to)); });
  const load = () => pages ||= fetch('pages.json').then(r => r.json());
  const pics = {}; // picture packs, home page first
  const paint = () => document.querySelectorAll('img[data-i]').forEach(i => { if (pics[i.dataset.i]) { i.src = pics[i.dataset.i]; i.removeAttribute('data-i'); } });
  const pack = n => fetch('images-' + n + '.json').then(r => r.json()).then(o => { Object.assign(pics, o); paint(); }).catch(() => {});
  pack(0).then(() => Promise.all([1, 2, 3, 4].map(pack)));
  async function show(id, part, keep) {
    let all; try { all = await load(); } catch { pages = null; main.innerHTML = '<div class="band"><p class="note">This page did not load. Check your connection and choose it again.</p></div>'; return; }
    const p = all[id] || all['404'];
    main.innerHTML = p[2].replace(/src="\/img\/([\w-]+)\.webp"/g, 'data-i="$1"').replaceAll('"/media/', '"media/'); now = id; fix(); paint(); AAPNA.init();
    document.querySelectorAll('.nav a').forEach(a => a.getAttribute('href') === '#' + id ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
    if (keep) return;
    const t = part && document.getElementById(part); if (t) t.scrollIntoView(); else scrollTo(0, 0);
    main.focus({ preventScroll: true });
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[data-to]'); if (!a || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); const id = slug(a.dataset.to), part = a.dataset.to.split('#')[1];
    if (id === now) { const t = part && document.getElementById(part); t ? t.scrollIntoView() : scrollTo(0, 0); return; }
    history.pushState(null, '', '#' + id); load().catch(() => {}).then(() => document.startViewTransition && !matchMedia('(prefers-reduced-motion:reduce)').matches ? document.startViewTransition(() => show(id, part)) : show(id, part));
  });
  addEventListener('popstate', () => { const id = location.hash.slice(1) || 'home'; if (id !== now && id !== 'main') show(id); });
  fix(); window.AAPNA_LINKS = fix;
  const start = async d => { // keeps the open page and typed text through a new version
    const id = location.hash.slice(1) || d.id || 'home';
    if (id !== 'main' && id !== 'home') await show(id, null, true); else load().catch(() => { pages = null; });
    Object.entries(d.f || {}).forEach(([k, v]) => { const el = document.getElementById(k); if (el) el.value = v; });
  };
  const hot = window.claude?.hot;
  hot?.snapshot?.(() => ({ id: now, f: Object.fromEntries([...document.querySelectorAll('input,textarea,select')].map(i => [i.id, i.value])) }));
  hot?.ready ? hot.ready(start) : start(hot?.data ?? {});
})();
