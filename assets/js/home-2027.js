/* ============================================================
   Stray Dog Media — 2027 homepage behaviour
   Runs after main.js (language toggle, menu, video player).
   - Quote form: pathway preselect, event/business branches,
     validation, honest success/failure states, campaign fields.
   - Tracking: quote clicks, form start, successful submit,
     video plays, pathway clicks. Never sends names, emails,
     phone numbers or free text.
   - Consent: GA4 loads only if configured AND accepted.
   ============================================================ */
(function () {
  var CFG = window.SDM_CONFIG || {};
  var HTMLEL = document.documentElement;
  function curLang() { return HTMLEL.getAttribute('data-lang') === 'en' ? 'en' : 'fr'; }

  /* ---------- tracking ---------- */
  window.dataLayer = window.dataLayer || [];
  function track(name, params) {
    var p = params || {};
    p.page_language = curLang();
    window.dataLayer.push(Object.assign({ event: name }, p));
    if (typeof window.gtag === 'function') window.gtag('event', name, p);
  }
  window.sdmTrack = track;

  /* ---------- consent + GA4 ---------- */
  var KEY = 'sdm-analytics-consent';
  function loadGA() {
    if (!CFG.GA4_ID || window.gtag) return;
    if (!/(^|\.)straydogmedia\.ca$/.test(location.hostname)) return;   // never count previews or local copies
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CFG.GA4_ID);
    document.head.appendChild(s);
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', CFG.GA4_ID, { anonymize_ip: true });
  }
  var banner = document.getElementById('consent');
  if (CFG.GA4_ID && banner && /(^|\.)straydogmedia\.ca$/.test(location.hostname)) {
    var choice = null;
    try { choice = localStorage.getItem(KEY); } catch (e) {}
    if (choice === 'granted') loadGA();
    else if (choice !== 'denied') banner.hidden = false;
    banner.addEventListener('click', function (e) {
      var b = e.target.closest('[data-consent]');
      if (!b) return;
      var v = b.getAttribute('data-consent');
      try { localStorage.setItem(KEY, v); } catch (err) {}
      banner.hidden = true;
      if (v === 'granted') loadGA();
    });
  }

  /* ---------- small language extras main.js doesn't cover ---------- */
  function syncLangExtras() {
    var l = curLang();
    document.querySelectorAll('[data-alt-fr]').forEach(function (img) {
      var a = img.getAttribute('data-alt-' + l); if (a) img.alt = a;
    });
    var lf = document.querySelector('#quote-form [name=language]'); if (lf) lf.value = l;
    var pl = document.getElementById('q-lang');
    if (pl && !pl.dataset.touched) pl.value = l;
    var subj = document.querySelector('#quote-form [name=_subject]');
    if (subj) subj.value = l === 'en' ? 'Quote request — straydogmedia.ca' : 'Demande de soumission — straydogmedia.ca';
  }
  new MutationObserver(syncLangExtras).observe(HTMLEL, { attributes: true, attributeFilter: ['data-lang'] });
  syncLangExtras();


  /* ---------- 2026 stats: count up once when seen; format per language ---------- */
  var nums = document.querySelectorAll('.stat__num[data-count]');
  function fmtStat(el, v) {
    var l = curLang(), n = Math.round(v);
    var txt = n.toLocaleString(l === 'fr' ? 'fr-CA' : 'en-CA');
    if (el.hasAttribute('data-pct')) txt = l === 'fr' ? txt + '\u00a0%' : txt + '%';
    if (el.hasAttribute('data-plus')) txt += '+';
    el.textContent = txt;
  }
  function finalAll() { nums.forEach(function (el) { fmtStat(el, +el.getAttribute('data-count')); }); }
  finalAll();
  new MutationObserver(finalAll).observe(HTMLEL, { attributes: true, attributeFilter: ['data-lang'] });
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!calm && 'IntersectionObserver' in window && nums.length) {
    var grid = document.querySelector('.stats__grid');
    var io = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      var t0 = performance.now(), dur = 1600;
      (function tick(now) {
        var k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
        nums.forEach(function (el) { fmtStat(el, e * +el.getAttribute('data-count')); });
        if (k < 1) requestAnimationFrame(tick); else finalAll();
      })(t0);
    }, { threshold: 0.35 });
    io.observe(grid);
  }

  /* ---------- mobile menu: keep aria-expanded honest ---------- */
  var mBtn = document.getElementById('mobile-toggle'), mMenu = document.getElementById('mobile-menu');
  if (mBtn && mMenu) {
    new MutationObserver(function () { mBtn.setAttribute('aria-expanded', String(mMenu.classList.contains('open'))); })
      .observe(mMenu, { attributes: true, attributeFilter: ['class'] });
  }

  /* ---------- clicks: quote buttons, pathways, videos ---------- */
  var form = document.getElementById('quote-form');
  var typeSel = document.getElementById('q-type');
  function setType(t) {
    if (!typeSel || !t) return;
    typeSel.value = t;
    typeSel.dispatchEvent(new Event('change'));
    var pw = form && form.querySelector('[name=pathway]'); if (pw) pw.value = t;
  }
  function tick(v) {
    var b = form && form.querySelector('[name=services][value="' + v + '"]'); if (b) b.checked = true;
  }
  function setFunding() {
    var f = document.getElementById('q-fund'); if (f) { f.checked = true; f.dispatchEvent(new Event('change')); }
  }
  // Once strAI's funding questionnaire is released, SDM_CONFIG.FUNDING_URL sends funding buttons there
  // (e.g. https://strai.ca/?source=sdm&service={service}&lang={lang}#financement). Until then they open the quote form.
  function fundingLinks() {
    if (!CFG.FUNDING_URL) return;
    document.querySelectorAll('[data-fund-service]').forEach(function (a) {
      a.href = CFG.FUNDING_URL.replace('{service}', encodeURIComponent(a.getAttribute('data-fund-service')))
                              .replace('{lang}', curLang());
      a.target = '_blank'; a.rel = 'noopener';
      a.removeAttribute('data-funding');
    });
  }
  fundingLinks();
  new MutationObserver(fundingLinks).observe(HTMLEL, { attributes: true, attributeFilter: ['data-lang'] });
  document.addEventListener('click', function (e) {
    var el = e.target.closest('[data-track], [data-quote-type]');
    if (!el) return;
    var qt = el.getAttribute('data-quote-type');
    if (qt) setType(qt);
    var sv = el.getAttribute('data-service'); if (sv) tick(sv);
    if (el.hasAttribute('data-funding')) setFunding();
    var ev = el.getAttribute('data-track');
    if (ev === 'quote_click') track('quote_click', { location: el.getAttribute('data-track-where') || 'page', project_type: qt || '' });
    if (ev === 'pathway_click') track('pathway_click', { pathway: qt || '' });
    if (ev === 'funding_click') track('funding_click', { location: el.getAttribute('data-track-where') || 'page', service: el.getAttribute('data-fund-service') || '' });
    if (ev === 'case_click' || ev === 'strai_click') track(ev, { link: (el.getAttribute('href') || '').slice(0, 120) });
    if (ev === 'video_play') {
      var t = el.querySelector('.reel__title');
      track('video_play', { video: t ? t.getAttribute('data-en') : '' });
    }
  });
  // Links from outreach can preselect a path: straydogmedia.ca/?type=event#soumission
  try {
    var qs = new URLSearchParams(location.search);
    if (qs.get('type')) setType(qs.get('type'));
    qs.getAll('service').forEach(function (v) { if (/^[a-z-]{2,20}$/.test(v)) tick(v); });
    if (qs.get('funding') === '1') setFunding();
    ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) {
      var f = form && form.querySelector('[name=' + k + ']'); if (f && qs.get(k)) f.value = qs.get(k).slice(0, 100);
    });
    var rf = form && form.querySelector('[name=referrer]');
    if (rf && document.referrer && document.referrer.indexOf(location.host) === -1) rf.value = document.referrer.slice(0, 200);
  } catch (e) {}

  if (!form) return;

  /* ---------- branches ---------- */
  function showBranch() {
    var v = typeSel ? typeSel.value : '';
    form.querySelectorAll('.branch').forEach(function (fs) {
      var on = fs.getAttribute('data-branch') === v;
      fs.hidden = !on;
      fs.querySelectorAll('input,select').forEach(function (i) { i.disabled = !on; });
    });
  }
  if (typeSel) typeSel.addEventListener('change', showBranch);
  showBranch();
  var pl = document.getElementById('q-lang');
  if (pl) pl.addEventListener('change', function () { pl.dataset.touched = '1'; });

  /* ---------- form start (once) ---------- */
  var started = false;
  form.addEventListener('input', function () {
    if (started) return; started = true;
    track('form_start', { project_type: typeSel ? typeSel.value : '' });
  });

  /* ---------- validation + submit ---------- */
  var errBox = form.querySelector('.quote__error');
  var MSG = {
    fr: { missing: 'Il manque votre nom ou votre courriel.', email: 'Cette adresse courriel ne semble pas valide.',
          fail: 'L’envoi n’a pas fonctionné. Vos réponses sont conservées : réessayez, ou écrivez à straydogmedia.ca@gmail.com.',
          sending: 'Envoi…' },
    en: { missing: 'Your name or email is missing.', email: 'That email address doesn’t look right.',
          fail: 'The request didn’t go through. Your answers are still here: try again, or email straydogmedia.ca@gmail.com.',
          sending: 'Sending…' }
  };
  function showErr(msg, field) {
    errBox.textContent = msg; errBox.hidden = false;
    if (field) { field.setAttribute('aria-invalid', 'true'); field.focus(); }
  }
  var sending = false;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (sending) return;
    var l = curLang();
    errBox.hidden = true;
    form.querySelectorAll('[aria-invalid]').forEach(function (f) { f.removeAttribute('aria-invalid'); });
    var name = form.querySelector('[name=name]'), email = form.querySelector('[name=email]');
    if (!name.value.trim()) return showErr(MSG[l].missing, name);
    if (!email.value.trim()) return showErr(MSG[l].missing, email);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) return showErr(MSG[l].email, email);

    var btn = form.querySelector('[type=submit]');
    var label = btn.innerHTML;
    sending = true; btn.disabled = true; btn.textContent = MSG[l].sending;
    var endpoint = CFG.LEAD_ENDPOINT || form.action;
    // Review previews send nothing: they show the success state only.
    var send = CFG.PREVIEW ? Promise.resolve({ ok: true }) : fetch(endpoint, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
    // Copy to the n8n intake (Notion lead + bilingual acknowledgement). Fire-and-forget: Formspree stays the
    // delivery that counts, so a sleeping n8n host never loses a lead. Off while SDM_CONFIG.INTAKE_URL is empty.
    if (!CFG.PREVIEW && CFG.INTAKE_URL) {
      try { fetch(CFG.INTAKE_URL, { method: 'POST', body: new FormData(form), mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (err) {}
    }
    send
      .then(function (res) {
        if (!res.ok) throw new Error(String(res.status));
        var fundF = document.getElementById('q-fund');
        track('form_submit_success', { project_type: typeSel ? typeSel.value : '', funding: fundF && fundF.checked ? 'yes' : 'no', page: form.querySelector('[name=source_page]').value });
        form.hidden = true;
        var ok = document.getElementById('quote-success');
        ok.hidden = false; ok.focus();
      })
      .catch(function () {
        sending = false; btn.disabled = false; btn.innerHTML = label;
        showErr(MSG[l].fail);
      });
  });
})();
