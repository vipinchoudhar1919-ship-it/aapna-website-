// Navigation, motion, video, pod selector, filters and forms. Call AAPNA.init() after new content is added.
(() => {
  const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)];
  const html = document.documentElement, calm = matchMedia('(prefers-reduced-motion:reduce)');
  let still = calm.matches; html.classList.add('js');
  const closeMenus = () => $$('.nav .open').forEach(li => { li.classList.remove('open'); $('button', li).setAttribute('aria-expanded', false); });
  const closeAll = () => { closeMenus(); $('.top').classList.remove('menu'); $('.burger').setAttribute('aria-expanded', false); };

  // Video: loads near the screen, plays only while visible, and obeys the pause button.
  const play = v => { if (v.dataset.src) { v.src = v.dataset.src; delete v.dataset.src; } v.muted = true; if (!still) v.play().catch(() => {}); };
  const films = new IntersectionObserver(es => es.forEach(e => { e.target._on = e.isIntersecting; if (!e.isIntersecting) e.target.pause(); else if (!e.target.closest('.prac') || e.target.classList.contains('is')) play(e.target); }), { rootMargin: '25% 0px' });
  const seen = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; seen.unobserve(e.target); e.target.classList.add('is'); $$('.stat', e.target).forEach(count); }), { rootMargin: '0px 0px -8% 0px' });
  function count(el) {
    const m = el.textContent.match(/^(\D*)([\d,]+)(.*)$/); if (!m || still || el._c || /WCAG/.test(m[1])) return; el._c = 1;
    const to = +m[2].replace(/,/g, ''), full = el.textContent, t0 = performance.now(); el.setAttribute('aria-label', full);
    const step = t => { const k = Math.min(1, (t - t0) / 1400), v = Math.round(to * (1 - (1 - k) ** 4)); el.textContent = k < 1 ? m[1] + v.toLocaleString('en-US') + m[3] : full; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }
  let hero, reel, lit, prac, now = -1, quotes, auto;
  function scroll() {
    const h = innerHeight; $('.top').classList.toggle('on', scrollY > 30);
    if (hero && !calm.matches) hero.style.setProperty('--p', Math.min(1, scrollY / h).toFixed(3));
    if (reel) { const r = reel.parentElement.getBoundingClientRect(); reel.style.setProperty('--q', calm.matches ? 1 : Math.max(0, Math.min(1, (h - r.top) / (h * .75))).toFixed(3)); }
    if (lit) { const r = lit.getBoundingClientRect(), k = (h * .86 - r.top) / (r.height + h * .3), w = lit.children; for (let i = 0; i < w.length; i++) w[i].classList.toggle('is', calm.matches || i / w.length < k); }
    if (prac) {
      const items = $$('li.p', prac), mid = h * (innerWidth < 901 ? .72 : .52); let n = 0;
      items.forEach((li, i) => { if (li.getBoundingClientRect().top < mid) n = i; });
      if (n !== now) { const v = $$('video', prac); v.forEach((x, i) => { x.classList.toggle('was', i === now); x.classList.toggle('is', i === n); if (i === n) play(x); else setTimeout(() => x.classList.contains('is') || x.pause(), 900); }); now = n; }
    }
  }
  let due; addEventListener('scroll', () => { due ||= requestAnimationFrame(() => { due = 0; scroll(); }); }, { passive: true }); addEventListener('resize', scroll);

  function init() {
    films.disconnect(); seen.disconnect(); now = -1; clearInterval(auto);
    hero = $('.hero'); reel = $('.reel'); lit = $('.lit'); prac = $('.prac'); quotes = $('.turn');
    if (lit && !lit.children.length) lit.innerHTML = lit.textContent.trim().split(/\s+/).map(w => '<span>' + w + '</span>').join(' ');
    $$('main video[data-src],main video[loop]').forEach(v => films.observe(v));
    const kids = $$('main .three>*,main .people>*,main .defs>*,main .steps>*,main .posts>*,main .prods>*,main .pods>*,main .port>*,main .time>li,main .results>*,main .photos>*,main .head,main .split>*,main .quotes>*,main .svc>section,main .badges>*');
    kids.forEach(e => { e.classList.add('see'); const i = [...e.parentElement.children].indexOf(e); e.style.setProperty('--d', i % 4); seen.observe(e); });
    $$('main .gal .stat').forEach(e => { const p = e.closest('.big'); seen.observe(p); });
    if (quotes) turn(0);
    if ($('.podgrid') && !still) { const step = () => { const a = $$('.ring g[role]'); if (a.length && !still) pick(a[(a.findIndex(x => x.getAttribute('aria-checked') === 'true') + 1) % a.length]); }; auto = setInterval(step, 3600); }
    motionLabel(); scroll(); $$('main .see').forEach(e => { if (!e.classList.contains('is')) seen.observe(e); }); window.HOMES && window.HOMES();
  }
  let q = 0; function turn(d) { const f = $$('figure', quotes); q = (q + d + f.length) % f.length; f.forEach((x, i) => x.classList.toggle('is', i === q)); }
  function motionLabel() { html.classList.toggle('still', still); $$('.motion').forEach(b => b.textContent = still ? 'Play motion' : 'Pause motion'); }

  document.addEventListener('click', e => {
    const t = e.target, menu = t.closest('.nav>li>button');
    if (menu) { const li = menu.parentElement, open = !li.classList.contains('open'); closeMenus(); li.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); return; }
    if (t.closest('.burger')) { const on = $('.top').classList.toggle('menu'); $('.burger').setAttribute('aria-expanded', on); if (!on) closeMenus(); return; }
    if (!t.closest('.top') || t.closest('.top a')) closeAll();
    if (t.closest('.motion')) { still = !still; motionLabel(); $$('main video[loop]').forEach(v => still ? v.pause() : v._on && (!v.closest('.prac') || v.classList.contains('is')) && play(v)); return; }
    if (t.closest('[data-film]')) { const d = $('#film'), v = $('video', d); if (v.dataset.src) { v.src = v.dataset.src; delete v.dataset.src; } d.showModal(); v.currentTime = 0; v.play().catch(() => {}); return; }
    if (t.closest('[data-close]') || t.id === 'film') $('#film').close();
    const go = t.closest('[data-go]'); if (go) { const g = $('.gal'); g.scrollBy({ left: +go.dataset.go * (g.firstElementChild.offsetWidth + 22), behavior: still ? 'auto' : 'smooth' }); }
    const tn = t.closest('[data-turn]'); if (tn) turn(+tn.dataset.turn);
    const chip = t.closest('.chip'); if (chip) { $$('.chip', chip.parentElement).forEach(c => c.setAttribute('aria-pressed', c === chip)); filter(chip.dataset.f); }
    const seg = t.closest('.ring g[role]'); if (seg) { clearInterval(auto); pick(seg); }
  });
  document.addEventListener('close', e => { const v = $('video', e.target); v && v.pause(); }, true);
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { const b = $('.nav .open>button') || ($('.top.menu') && $('.burger')); closeAll(); b && b.focus(); }
    const seg = e.target.closest && e.target.closest('.ring g[role]'); if (!seg) return;
    clearInterval(auto); const all = $$('.ring g[role]'), step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (step) { e.preventDefault(); const n = all[(all.indexOf(seg) + step + all.length) % all.length]; pick(n); n.focus(); }
    if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); pick(seg); }
  });
  function pick(g) {
    $$('.ring g[role]').forEach(x => { const on = x === g; x.setAttribute('aria-checked', on); x.setAttribute('tabindex', on ? 0 : -1); $('path', x).setAttribute('d', on ? x.dataset.on : x.dataset.off); });
    $('#role-name').textContent = g.dataset.name; $('#role-text').textContent = g.dataset.text;
    const r = $('.role'); r.classList.remove('swap'); void r.offsetWidth; r.classList.add('swap');
  }
  function filter(f) {
    let n = 0; $$('[data-kind]').forEach(x => { x.hidden = f !== 'All' && x.dataset.kind !== f; n += !x.hidden; if (!x.hidden) x.classList.add('is'); });
    const c = $('#count'); if (c) c.textContent = n + ' shown';
  }
  document.addEventListener('input', e => {
    if (e.target.id !== 'svc-search') return; const s = e.target.value.trim().toLowerCase(); let n = 0;
    $$('.svc section').forEach(x => { let k = 0; $$('li', x).forEach(li => { li.hidden = !li.textContent.toLowerCase().includes(s); k += !li.hidden; }); x.hidden = !k; x.classList.add('is'); n += k; });
    $('#svc-none').hidden = n > 0;
  });
  // Forms: set data-endpoint on the form to connect it. Until then it says plainly that nothing was sent.
  document.addEventListener('submit', async e => {
    const f = e.target.closest('form[data-form]'); if (!f) return; e.preventDefault(); let bad;
    $$('input,select,textarea', f).forEach(i => {
      const m = i.required && !i.value.trim() ? i.dataset.msg : i.type === 'email' && i.value && !/^\S+@\S+\.\S+$/.test(i.value) ? 'Enter an email address like name@company.com.' : '';
      i.setAttribute('aria-invalid', !!m); const er = document.getElementById(i.id + '-e'); if (er) er.textContent = m; if (m && !bad) bad = i;
    });
    const out = $('.note', f); if (bad) { bad.focus(); return; } out.hidden = false;
    if (!f.dataset.endpoint) { out.textContent = 'Your details are complete, but this form is not connected yet, so nothing was sent. Please email ' + f.dataset.mail + '.'; return; }
    try { const r = await fetch(f.dataset.endpoint, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } }); if (!r.ok) throw 0; out.textContent = 'Thank you. We have your message and will reply by email.'; f.reset(); }
    catch { out.textContent = 'The message did not go through. Try again, or email ' + f.dataset.mail + '.'; }
  });
  window.AAPNA = { init }; init();
})();
