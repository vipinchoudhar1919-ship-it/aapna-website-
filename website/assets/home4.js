// Homepage features: pinned opening film, industry carousel, showcase tabs, turning certificate display, pod picker, booking calendar. AIVA works on every page.
(() => {
  const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)], still = () => document.documentElement.classList.contains('still');
  let run = 0, auto, hold = false, dir = 1;
  const SAY = ['AI-enabled IT Commandos', 'CMMI Level 3 delivery', 'New Delhi, Dallas and Brisbane'];
  function home() {
    run++; clearInterval(auto); hold = false; const id = run, hv = $('#hv'); document.documentElement.toggleAttribute('data-home', !!hv); if (!hv) return;
    if (hv.dataset.src) { hv.src = hv.dataset.src; delete hv.dataset.src; } hv.muted = true; if (!still()) hv.play().catch(() => {});
    film(id, hv); deliver(id); ats(id); certs(id); crew(id);
    const c = $('.h-cards'); c.addEventListener('scroll', () => bar(c), { passive: true }); bar(c); let over = false; c.onpointerenter = c.onfocusin = () => { over = true; }; c.onpointerleave = c.onfocusout = () => { over = false; };
    auto = setInterval(() => { if (!hold && !over && !still()) move(1, true); }, 3600);
    cal.at = null; cal.pick = null; draw();
  }
  // The film stage is pinned while the page scrolls through it. q runs 0 to 1 over that distance.
  function film(id, hv) {
    const f = $('.h-film'), stage = $('.h-stage'), copy = $('.h-copy'), say = $('.h-say'), words = $$('.h-words .w'), calm = matchMedia('(prefers-reduced-motion:reduce)');
    const part = (q, a, b) => Math.max(0, Math.min(1, (q - a) / (b - a))), ease = x => x * x * (3 - 2 * x); let asked = false;
    const paint = () => {
      asked = false; if (id !== run) return; const flat = calm.matches || innerHeight < 560; f.classList.toggle('flat', flat);
      const q = flat ? 0 : part(-f.getBoundingClientRect().top, 0, f.offsetHeight - innerHeight), out = part(q, .01, .17), on = flat ? 1 : part(q, .2, .3), set = (k, v) => stage.style.setProperty(k, v.toFixed(3));
      set('--out', out); set('--sink', ease(part(q, .03, .56))); set('--on', on); copy.classList.toggle('gone', out === 1); copy.inert = out > .6;
      stage.classList.toggle('live', on > .5 && !calm.matches); words.forEach((w, i) => w.style.setProperty('--o', flat ? 1 : part(q, .3 + i / words.length * .36, .36 + i / words.length * .36).toFixed(2)));
      const seen = q < .6 && f.getBoundingClientRect().bottom > 0; if (seen && !still()) { if (hv.paused) hv.play().catch(() => {}); } else hv.pause();
      const nv = $('#nv'), inside = (flat || q > .14) && f.getBoundingClientRect().bottom > 0; if (inside && !nv.src && nv.dataset.src) nv.src = nv.dataset.src; if (inside && !still() && !calm.matches) { if (nv.paused) nv.play().catch(() => {}); } else if (!nv.paused) nv.pause();
    };
    const ask = () => { if (!asked) { asked = true; requestAnimationFrame(paint); } };
    addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); paint();
    $('.h-cue').onclick = () => scrollTo({ top: f.offsetTop + (f.classList.contains('flat') ? say.offsetTop : (f.offsetHeight - innerHeight) * .78), behavior: still() ? 'auto' : 'smooth' });
    const t = $('#typed'); let n = 0, p = SAY[0].length, back = true, rest = 14;
    clearInterval(typer); typer = setInterval(() => { if (id !== run) return clearInterval(typer); if (still() || copy.inert) return; if (rest) return rest--; p += back ? -1 : 1; if (p < 0) { back = false; p = 0; n = (n + 1) % SAY.length; } t.textContent = SAY[n].slice(0, p); if (!back && p === SAY[n].length) { back = true; rest = 34; } }, 60);
  }
  let typer;
  // Delivery journey. Scrolling moves the team along one line; the track follows and each step builds itself as they arrive.
  function deliver(id) {
    const box = $('.d-run'), track = $('.d-track'), view = $('.d-view'), steps = $$('.d-step'), dots = $$('.d-step>i'), [base, on] = $$('.d-line path'), team = $('.d-team'), calm = matchMedia('(prefers-reduced-motion:reduce)'), cl = x => Math.max(0, Math.min(1, x));
    let X = [], Y = 0, W = 0, T = 0, len = 0, sw = 0, flat = false, at = -1, goal = 0, raf = 0;
    const size = () => {
      flat = calm.matches || innerHeight < 560; box.classList.toggle('flat', flat); if (flat) return; W = view.clientWidth; sw = W <= 640 ? W * .84 : Math.max(400, Math.min(560, W * .325)); track.style.setProperty('--sw', sw + 'px'); T = track.scrollWidth;
      const o = track.getBoundingClientRect(); X = dots.map(e => { const r = e.getBoundingClientRect(); Y = r.top - o.top + r.height / 2; return r.left - o.left + r.width / 2; }); X.push(X[5] + sw * .32);
      const h = innerHeight < 700 || W <= 640 ? 9 : 17; let d = `M${X[0]} ${Y}`; for (let i = 1; i < 7; i++) { const m = X[i] - X[i - 1], s = i % 2 ? -h : h * .4; d += `C${X[i - 1] + m * .35} ${Y + s * 1.6} ${X[i] - m * .35} ${Y + s * 1.6} ${X[i]} ${Y}`; } base.setAttribute('d', d); on.setAttribute('d', d); len = on.getTotalLength(); on.style.strokeDasharray = len + ' ' + len; aim(); at = goal; draw(at);
    };
    const aim = () => { goal = cl(-box.getBoundingClientRect().top / (box.offsetHeight - innerHeight)); };
    const draw = q => {
      const near = cl(1 - box.getBoundingClientRect().top / innerHeight), l = cl((q - .02) / .93) * len, p = on.getPointAtLength(l); on.style.strokeDashoffset = len - l; team.style.transform = `translate(${(p.x - 27).toFixed(1)}px,${p.y.toFixed(1)}px) translateY(-50%)`;
      const x = Math.max(0, Math.min(T - W, p.x - W * (W <= 640 ? .16 : .36))); track.style.transform = `translate3d(${-x.toFixed(1)}px,0,0)`;
      steps.forEach((e, i) => { e.style.setProperty('--d', (i ? cl((p.x - X[i] + sw * .72) / (sw * .85)) : cl((near - .35) / .6)).toFixed(3)); e.classList.toggle('is', p.x >= X[i] - 4); });
    };
    const tick = () => { raf = 0; if (id !== run || flat) return; aim(); at = still() ? goal : at + (goal - at) * .16; if (Math.abs(goal - at) < .0004) at = goal; draw(at); if (at !== goal) raf = requestAnimationFrame(tick); };
    const ask = () => { if (id === run && !raf) raf = requestAnimationFrame(tick); };
    addEventListener('scroll', ask, { passive: true }); addEventListener('resize', () => id === run && size()); size(); document.fonts && document.fonts.ready.then(() => id === run && size());
  }
  // Team scene. Portraits spread out from the headline, leaders are introduced in turn, then scrolling opens the team photo.
  function crew(id) {
    const sec = $('.h-team'), st = $('.t-stage'), copy = $('.t-copy'), who = $('.t-who'), calm = matchMedia('(prefers-reduced-motion:reduce)').matches, cl = x => Math.max(0, Math.min(1, x)), io = x => x * x * (3 - 2 * x), back = x => 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2;
    const F = $$('.t-face').map((e, i) => ({ e, d: e.dataset.p.split(',').map(Number), m: e.dataset.m ? e.dataset.m.split(',').map(Number) : null, i, b: i * 1.7 })), L = F.filter(f => f.e.dataset.n);
    let W, H, up = 0, vis = false, born = 0, last = 0, mx = 0, my = 0, tx = 0, ty = 0, now = -1, turn = 0, hold = false, flat = false, clock = 0;
    const size = () => { flat = calm || innerHeight < 560; sec.classList.toggle('flat', flat); if (flat) return; W = st.clientWidth; H = st.clientHeight; const ph = W <= 640, u = Math.min(W / 100, H / 58), top = ph ? 104 : 116, ch = copy.offsetHeight; up = top - (H - ch) / 2; const room = H - top - ch - (ph ? 128 : 72); st.style.setProperty('--ph', Math.round(Math.max(170, Math.min(room, (W - 40) / (ph ? 1.15 : 2.5)))) + 'px');
      for (const f of F) { const p = ph && f.m ? f.m : f.d, s = ph && f.m ? p[2] * W / 100 : p[2] * u; f.x = (p[0] / 100 - .5) * W; f.y = (p[1] / 100 - .5) * H; f.s = s; f.z = f.d[3]; f.e.style.width = f.e.style.height = s + 'px'; f.e.style.margin = `${H / 2 - s / 2}px 0 0 ${W / 2 - s / 2}px`; } };
    const show = n => { if (n === now) return; now = n; F.forEach(f => f.e.classList.toggle('now', f === L[n])); who.classList.add('sw'); setTimeout(() => { if (id !== run) return; const e = L[now].e; $('b', who).textContent = e.dataset.n; $('span', who).textContent = e.dataset.r; who.classList.remove('sw'); }, 260); };
    const loop = t => {
      if (id !== run) return; requestAnimationFrame(loop); const d = Math.min(50, t - last); last = t; if (!vis || flat) return; const top = sec.getBoundingClientRect().top; if (!born && top < H * .45) born = t; if (!still()) clock += d;
      const q = cl(-top / (sec.offsetHeight - H)), k = io(cl((q - .06) / .6)), ph = cl((q - .2) / .52), age = still() && born ? 9999 : born ? t - born : 0; tx += (mx - tx) * .07; ty += (my - ty) * .07;
      for (const f of F) { const a = back(cl((age - f.i * 45) / 1000)), bob = Math.sin(clock / 1500 + f.b), w = f.e.classList.contains('now') ? 1.12 : 1; f.g = (f.g || 1) + (w - (f.g || 1)) * .12; const go = a * (1 + k * (W <= 640 ? 1.2 + f.z * 1.6 : f.z * 1.05)); f.e.style.transform = `translate3d(${(f.x * go + tx * f.z * 16).toFixed(1)}px,${(f.y * go + ty * f.z * 12 + bob * 6 * f.z).toFixed(1)}px,0) scale(${(Math.max(0, a) * f.g * (1 + k * f.z * .7)).toFixed(3)})`; f.e.style.opacity = (cl(age / 300 - f.i * .15) * (1 - cl((k - .45) / .5))).toFixed(2); f.e.style.visibility = k > .92 ? 'hidden' : ''; }
      st.style.setProperty('--up', (up * io(cl((q - .08) / .48))).toFixed(1)); st.style.setProperty('--gone', cl(k * 5).toFixed(2)); st.style.setProperty('--pk', (1 - (1 - ph) ** 3).toFixed(3)); st.style.setProperty('--po', cl(ph * 3.5).toFixed(2));
      if (age > 1500 && now < 0) show(0); else if (!hold && !still() && now >= 0 && k < .1 && (turn += d) > 2800) { turn = 0; show((now + 1) % L.length); }
    };
    size(); new ResizeObserver(() => id === run && size()).observe(document.documentElement); addEventListener('resize', () => id === run && size()); requestAnimationFrame(loop); new IntersectionObserver(e => { vis = e[0].isIntersecting; }).observe(sec);
    st.onpointermove = e => { if (e.pointerType !== 'mouse' || still()) return; const r = st.getBoundingClientRect(); mx = -((e.clientX - r.left) / W * 2 - 1); my = -((e.clientY - r.top) / H * 2 - 1); };
    const over = e => { const f = e.target.closest && e.target.closest('.t-face'), n = L.findIndex(l => l.e === f); hold = n >= 0; if (hold) { turn = 0; show(n); } }; st.onpointerover = over; st.onclick = over; st.onpointerleave = () => { hold = false; mx = my = 0; };
  }
  // Certificates on a turntable. It moves on every 4.5 s, and can be dragged or chosen from the list.
  function certs(id) {
    const st = $('.c-stage'), ring = $('.c-ring'), cards = $$('.c-card'), items = $$('.c-item'), N = cards.length, A = 360 / N, calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
    let a = calm ? 0 : 200, to = 0, at = 0, clock = 0, vis = false, last = 0, drag = null, over = false, shown = NaN;
    const pick = i => { at = (i % N + N) % N; clock = 0; items.forEach((e, k) => { e.classList.toggle('is', k === at); $('button', e).setAttribute('aria-expanded', k === at); e.style.setProperty('--k', 0); }); };
    const go = i => { const d = ((i - at) % N + N) % N, s = d > N / 2 ? d - N : d; to = Math.round(to / A) * A - s * A; pick(i); if (calm || still()) a = to; };
    const paint = () => { if (Math.abs(a - shown) < .01) return; shown = a; ring.style.setProperty('--a', a.toFixed(2)); cards.forEach((c, i) => { const k = Math.cos((a + i * A) * Math.PI / 180), f = Math.max(0, (k - .8) / .2); c.style.setProperty('--f', f.toFixed(3)); c.style.setProperty('--s', Math.min(.72, Math.max(0, (1 - k) * .6)).toFixed(3)); c.classList.toggle('on', f > .93); }); };
    const loop = now => { if (id !== run) return; requestAnimationFrame(loop); const d = Math.min(50, now - last); last = now; if (!vis) return; if (!drag) a += (to - a) * (1 - Math.exp(-d / 330)); paint(); if (still() || calm || drag || over) return; clock += d; items[at].style.setProperty('--k', Math.min(1, clock / 4500).toFixed(3)); if (clock > 4500) go(at + 1); }; paint(); requestAnimationFrame(loop);
    new IntersectionObserver(e => { vis = e[0].isIntersecting; }, { threshold: .2 }).observe(st);
    const box = $('.c-list'); box.onpointerenter = e => { over = e.pointerType === 'mouse'; }; box.onpointerleave = () => { over = false; }; items.forEach((e, i) => $('button', e).onclick = () => go(i));
    st.onpointerdown = e => { if (e.button) return; drag = { x: e.clientX, a, c: e.target.closest('.c-card'), m: 0 }; st.setPointerCapture(e.pointerId); };
    st.onpointermove = e => { const r = st.getBoundingClientRect(); if (e.pointerType === 'mouse' && !calm && !still()) { st.style.setProperty('--tx', ((e.clientX - r.left) / r.width * 2 - 1).toFixed(2)); st.style.setProperty('--ty', ((e.clientY - r.top) / r.height * 2 - 1).toFixed(2)); } if (drag) { drag.m = e.clientX - drag.x; a = to = drag.a + drag.m * .22; } };
    const drop = () => { if (!drag) return; const g = drag; drag = null; if (Math.abs(g.m) < 6) { to = Math.round(g.a / A) * A; if (g.c) go(+g.c.dataset.card); return; } const n = Math.round((a + Math.sign(g.m) * 10) / A); to = n * A; pick(-n); };
    st.onpointerup = st.onpointercancel = drop; st.onpointerleave = () => { st.style.setProperty('--tx', 0); st.style.setProperty('--ty', 0); };
  }
  // Résumé scene. Everything is worked out from t (0 to 13 s), so any step can be shown directly.
  const STEP = [0, 3, 6.6, 9.4, 13]; let atsT = 0;
  function ats(id) {
    const st = $('.a-stage'), cv = $('canvas', st), g = cv.getContext('2d'), ring = $('.a-ring'), segs = $$('.a-ring path'), rows = $$('.a-row'), rec = $('.a-rec'), btns = $$('[data-ats]'), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
    const cl = x => Math.max(0, Math.min(1, x)), io = x => x * x * (3 - 2 * x), out = x => 1 - (1 - x) ** 3, mix = (a, b, k) => a + (b - a) * k; let W, H, D, box, mid, end, cols, pw, ph, spr = [];
    let sd = 7; const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647, N = 60, P = [...Array(N)].map((_, i) => ({ x: rnd(), y: rnd(), r: (rnd() - .5) * 1.5, d: rnd() * 1.5, b: rnd() * 6.3, z: .8 + rnd() * .45, s: 3 + i / N * 2.5 + rnd() * .3, k: i % 3, n: i }));
    const sheet = k => { const c = document.createElement('canvas'), s = D * 1.3; c.width = (pw + 24) * s; c.height = (ph + 24) * s; const x = c.getContext('2d'); x.scale(s, s); x.translate(12, 9); x.shadowColor = 'rgba(50,60,20,.32)'; x.shadowBlur = 9 * s; x.shadowOffsetY = 4 * s; x.fillStyle = '#fff'; x.beginPath(); x.roundRect(0, 0, pw, ph, 4); x.fill(); x.shadowColor = 'transparent'; x.strokeStyle = '#d3d9ba'; x.lineWidth = .8; x.stroke();
      x.fillStyle = ['#92a33a', '#2a3018', '#c9d97a'][k]; x.beginPath(); x.arc(pw * .24, ph * .2, pw * .11, 0, 7); x.fill(); x.fillStyle = '#6d7550'; x.fillRect(pw * .42, ph * .13, pw * .4, 2.6); x.fillStyle = '#c3c9a8'; x.fillRect(pw * .42, ph * .22, pw * .28, 2); for (let i = 0; i < 5; i++) x.fillRect(pw * .13, ph * (.4 + i * .105), pw * [.74, .66, .72, .5, .6][(i + k) % 5], 2); return c; };
    const size = () => { const a = st.getBoundingClientRect(), rel = e => { const r = e.getBoundingClientRect(); return { x: r.left - a.left, y: r.top - a.top, w: r.width, h: r.height }; }; W = a.width; H = a.height; D = Math.min(2, devicePixelRatio || 1); cv.width = W * D; cv.height = H * D; box = rel($('.a-in')); const m = rel(ring), o = rel($('.a-out')); mid = { x: m.x + m.w / 2, y: m.y + m.h / 2, r: m.w / 2 }; end = { x: o.x, y: o.y + o.h / 2 }; pw = Math.max(30, Math.min(50, box.w / 9)); ph = pw * 1.32; cols = Math.max(6, Math.min(12, Math.round(Math.sqrt(N * box.w / box.h * 1.3)))); spr = [0, 1, 2].map(sheet); };
    const put = (p, x, y, r, s, o) => { if (o < .01) return; g.globalAlpha = o; g.save(); g.translate(x, y); g.rotate(r); g.scale(s, s); g.drawImage(spr[p.k], -pw / 2 - 12, -ph / 2 - 9, pw + 24, ph + 24); g.restore(); };
    const draw = (t, now) => {
      g.setTransform(D, 0, 0, D, 0, 0); g.clearRect(0, 0, W, H); const bye = 1 - cl((t - 12.4) / .6), rowsN = Math.ceil(N / cols), cw = box.w / cols, ch = box.h / rowsN, gs = Math.min(cw / (pw + 7), ch / (ph + 7)); let hit = 0;
      for (const p of P) {
        const sx = box.x + p.x * box.w * .92 + box.w * .04, sy = box.y + ph * .4 + p.y * (box.h - ph * .8), fl = Math.sin(now / 900 + p.b);
        if (t < p.s) { const k = out(cl((t - p.d) / 1.3)); put(p, mix(sx - W * .3 - 80, sx, k), mix(sy - 60, sy, k) + fl * 3, p.r * mix(3, .55, k) + fl * .03, p.z, cl(k * 1.6)); continue; }
        const a = (t - p.s) / .75; if (a < 1) { const k = io(a); if (a > .72) hit = Math.max(hit, 1 - (a - .72) / .28); put(p, mix(sx, mid.x, k), mix(sy, mid.y, k) - Math.sin(k * 3.14) * 46, p.r * .55 * (1 - k), mix(p.z, .42, k), 1); continue; }
        const c = (t - p.s - 1.15) / .95; if (c < 0) continue; const k = io(cl(c)), gx = box.x + (p.n % cols + .5) * cw, gy = box.y + ((p.n / cols | 0) + .5) * ch; put(p, mix(mid.x, gx, k), mix(mid.y, gy, k) + Math.sin(k * 3.14) * 40, (1 - k) * .5, mix(.4, gs, k), cl(c * 3) * bye * .92);
      }
      ring.style.setProperty('--hit', hit.toFixed(2)); const lit = t < 3.7 ? 0 : (t - 3.7) / 2.9 * 8; segs.forEach((e, i) => e.classList.toggle('is', lit > i && bye > .4));
      rows.forEach((e, i) => { e.style.setProperty('--o', (out(cl((t - 6.6 - i * .45) / .8)) * bye).toFixed(3)); e.style.setProperty('--g', out(cl((t - 7.1 - i * .45) / 1)).toFixed(3)); e.classList.toggle('ok', t > 10.2 + i * .55 && bye > .3); }); rec.style.setProperty('--o', (out(cl((t - 9.4) / .6)) * bye).toFixed(3));
      btns.forEach((e, i) => { const k = cl((t - STEP[i]) / (STEP[i + 1] - STEP[i])); e.firstChild.style.setProperty('--k', k); e.classList.toggle('is', k > 0 && k < 1); });
    };
    let last = 0, vis = false, dirty = true; const reset = () => { size(); dirty = true; }; new ResizeObserver(() => { if (id === run) reset(); }).observe(st); size(); atsT = calm || still() ? 12 : 0;
    const loop = now => { if (id !== run) return; requestAnimationFrame(loop); const d = Math.min(60, now - last); last = now; if (!vis && !dirty) return; if (!still() && vis) atsT = (atsT + d / 1000) % 13; else if (!dirty) return; dirty = false; draw(atsT, now); }; requestAnimationFrame(loop);
    new IntersectionObserver(e => { if (!vis && e[0].isIntersecting && !still() && atsT < .1) atsT = 0; vis = e[0].isIntersecting; }, { threshold: .15 }).observe(st);
    btns.forEach((b, i) => b.onclick = () => { atsT = still() ? [2.6, 5, 9, 12][i] : STEP[i] + .01; dirty = true; });
  }
  const bar = c => $('.h-bar i').style.setProperty('--k', Math.max(.08, (c.scrollLeft + c.clientWidth) / c.scrollWidth));
  function move(d, loop) { const c = $('.h-cards'), end = c.scrollLeft + c.clientWidth >= c.scrollWidth - 20; c.scrollTo({ left: loop && end ? 0 : c.scrollLeft + d * (c.firstElementChild.offsetWidth + 18), behavior: still() ? 'auto' : 'smooth' }); }
  const tab = b => $$('.h-tabs [role=tab]').forEach(t => { const on = t === b; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; $('#' + t.getAttribute('aria-controls')).hidden = !on; });

  // Calendar: weekdays from tomorrow, times in IST. Nothing is sent until an endpoint is connected.
  const cal = { at: null, pick: null, time: null, days: 60 }, today = () => { const p = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Kolkata' }).format(new Date()).split('-'); return new Date(+p[0], p[1] - 1, +p[2]); };
  function draw() {
    const t = today(); cal.at ||= new Date(t.getFullYear(), t.getMonth(), 1); const y = cal.at.getFullYear(), m = cal.at.getMonth(), max = new Date(t.getFullYear(), t.getMonth(), t.getDate() + cal.days);
    $('#mname').textContent = cal.at.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' }); $('[data-mon="-1"]').disabled = y === t.getFullYear() && m === t.getMonth(); $('[data-mon="1"]').disabled = new Date(y, m + 1, 1) > max;
    const off = (new Date(y, m, 1).getDay() + 6) % 7, n = new Date(y, m + 1, 0).getDate(); let h = ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'].map(d => `<span>${d}</span>`).join('') + '<span></span>'.repeat(off);
    for (let d = 1; d <= n; d++) { const x = new Date(y, m, d), ok = x > t && x <= max && x.getDay() % 6, on = cal.pick && +cal.pick === +x; h += `<button data-day="${d}" ${ok ? '' : 'disabled'} aria-pressed="${!!on}" aria-label="${x.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })}">${d}</button>`; }
    $('#days').innerHTML = h;
  }
  const slots = () => { $('#slots').innerHTML = ['10:30', '11:30', '14:00', '15:30', '17:00', '18:30'].map(s => `<button data-slot="${s}" aria-pressed="${cal.time === s}">${s}</button>`).join(''); $('#cform').hidden = !cal.time; };
  const when = () => cal.pick.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' }) + ' at ' + cal.time + ' IST';

  document.addEventListener('click', async e => {
    const q = s => e.target.closest(s); let b;
    if (b = q('[data-ind]')) { const d = +b.dataset.ind; if (d) move(d); else { hold = !hold; b.classList.toggle('off', hold); b.setAttribute('aria-label', hold ? 'Resume automatic scrolling' : 'Pause automatic scrolling'); } }
    if (b = q('.h-tabs [role=tab]')) tab(b);
    if (b = q('[data-clip]')) { const d = $('#film'), v = $('video', d); v.src = b.dataset.clip; v.loop = true; d.showModal(); v.play().catch(() => {}); }
    if (b = q('[data-hpod]')) { const v = JSON.parse(b.dataset.hpod); $$('[data-hpod]').forEach(x => x.setAttribute('aria-pressed', x === b)); $('#hd').textContent = v[2] + '. Analysis, engineering, testing and delivery work as one team.'; for (let i = 0; i < 4; i++) count($('#hp' + i), v[3 + i]); }
    if (b = q('[data-copy]')) { try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = 'Copied'; } catch { b.textContent = 'Select and copy'; } setTimeout(() => { b.textContent = 'Copy'; }, 2200); }
    if (b = q('[data-mon]')) { cal.at = new Date(cal.at.getFullYear(), cal.at.getMonth() + +b.dataset.mon, 1); draw(); }
    if (b = q('[data-day]')) { cal.pick = new Date(cal.at.getFullYear(), cal.at.getMonth(), +b.dataset.day); cal.time = null; $('#cnote').hidden = true; draw(); slots(); $(`[data-day="${b.dataset.day}"]`).focus(); }
    if (b = q('[data-slot]')) { cal.time = b.dataset.slot; $('#cnote').hidden = true; slots(); $(`[data-slot="${cal.time}"]`).focus(); }
    if (q('#confirm')) { const m = $('#b-mail'), ok = /^\S+@\S+\.\S+$/.test(m.value.trim()); $('#b-err').textContent = ok ? '' : 'Enter an email address like name@company.com.'; m.setAttribute('aria-invalid', !ok); if (!ok) return m.focus(); const n = $('#cnote'); n.hidden = false; n.innerHTML = ''; n.append('You chose ' + when() + '. Online booking is not connected yet, so nothing was sent. Email info@aapnainfotech.com with this time, or '); const a = document.createElement('a'); a.href = 'https://calendly.com/aapnainfotech/15min/'; a.textContent = 'book on Calendly'; n.append(a, '.'); }
    if (q('#aopen')) chat(!$('.apanel')); if (q('#aclose')) chat(false);
    if (q('.alog a')) setTimeout(() => $('.apanel') && chat(false), 0);
    if (b = q('.asug button')) ask(b.textContent);
  });
  function count(el, to) { const a = +el.textContent, t0 = performance.now(); if (still()) { el.textContent = to; return; } (function f(t) { const k = Math.min(1, (t - t0) / 600); el.textContent = Math.round(a + (to - a) * (1 - (1 - k) ** 3)); if (k < 1) requestAnimationFrame(f); })(t0); }
  document.addEventListener('keydown', e => { const t = e.target.closest?.('.h-tabs [role=tab]'), k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (t && k) { e.preventDefault(); const a = $$('.h-tabs [role=tab]'), n = a[(a.indexOf(t) + k + a.length) % a.length]; tab(n); n.focus(); } if (e.key === 'Escape' && $('.apanel')) chat(false); });

  // AIVA: ready answers matched on key words, with a hand-off to a person.
  const QA = [
    [/price|cost|pod|hire|developer|commando/i, 'AI Commando pods start at $15,900 a month for Ignite, $27,500 for Momentum and $41,500 for Scale.', '/hire-ai-developers/', 'Compare the pods'],
    [/\bai\b|agent|chatbot|machine|copilot/i, 'We build AI agents, knowledge assistants, chatbots and AI-generated reports that work inside your current systems.', '/applied-ai-agentic-solutions/', 'See AI services'],
    [/mobile|\bapp\b|apps|web|website/i, 'We design and build web platforms, enterprise apps and mobile apps for iOS and Android.', '/services/app-development-company/', 'See app development'],
    [/custom|software/i, 'Yes. We build enterprise, web and mobile software around your process, and you own the source code.', '/services/custom-software-development-company/', 'See custom software'],
    [/product|mera|zeko|aura|uknowva|hrms|fundoo/i, 'Our products include EA-AURA, Mera Work, Zeko AI, uKnowva HRMS and Fundoo Friday.', '/products/', 'See products'],
    [/mortgage|loan|title|lender/i, 'We connect systems and automate work across the US mortgage lifecycle, from origination to servicing.', '/mortgage-technology-solutions/', 'See mortgage technology'],
    [/test|\bqa\b|quality/i, 'Our testers cover functional, automated, performance and accessibility testing.', '/quality-assurance/', 'See QA services'],
    [/automat|rpa|integrat/i, 'We automate processes with UiPath, Power Platform and iPaaS integration.', '/robotic-process-automation/', 'See automation'],
    [/job|career|work at|vacanc/i, 'AAPNA is fully remote. You can send your details to our HR team.', '/careers/', 'See careers'],
    [/case|client|example/i, 'We have case studies in mortgage, logistics, telecom, insurance and the public sector.', '/case-studies/', 'Read case studies'],
    [/service|what do you do|offer/i, 'We offer AI, software engineering, app development, automation, QA and digital transformation.', '/services/', 'See all services'],
    [/contact|email|phone|call|talk|project|meet/i, 'Email info@aapnainfotech.com, call +91 966-748-2186 or book a time with our engineers.', '/contact/', 'Contact us']];
  const SUG = ['What services do you offer?', 'How can you help with AI?', 'How much does a pod cost?', 'What products do you have?', 'I want to discuss a project'];
  function chat(on) {
    const w = $('.aiva'); $('.apanel')?.remove(); $('#aopen').setAttribute('aria-expanded', on); if (!on) { $('#aopen').focus(); return; }
    const d = document.createElement('section'); d.className = 'apanel'; d.setAttribute('aria-label', 'AIVA assistant'); d.innerHTML = '<header>AIVA, AAPNA virtual assistant<button id="aclose" aria-label="Close">×</button></header><div class="alog" aria-live="polite"><p>Hello. I can answer common questions about AAPNA. What would you like to know?</p><div class="asug">' + SUG.map(s => `<button>${s}</button>`).join('') + '</div></div><form><input id="aq" aria-label="Your question" placeholder="Type a question" autocomplete="off"><button>Ask</button></form>'; w.prepend(d); $('#aq').focus();
    d.querySelector('form').onsubmit = e => { e.preventDefault(); const i = $('#aq'); if (i.value.trim()) ask(i.value.trim()); i.value = ''; };
  }
  function ask(t) {
    const l = $('.alog'), add = (s, c) => { const p = document.createElement('p'); p.textContent = s; if (c) p.className = c; l.append(p); return p; }; add(t, 'me');
    const a = QA.find(x => x[0].test(t)) || [0, 'I do not have a ready answer for that. Our team will.', '/contact/', 'Ask a person'];
    setTimeout(() => { const p = add(a[1] + ' '), k = document.createElement('a'); k.href = a[2]; k.textContent = a[3]; p.append(k); window.AAPNA_LINKS?.(); l.scrollTop = l.scrollHeight; }, still() ? 0 : 450); l.scrollTop = l.scrollHeight;
  }
  window.HOMES = home; home();
})();
