(function () {
  'use strict';
  var root = document.documentElement;
  var $ = function (s, p) { return (p || document).querySelector(s); };
  var $$ = function (s, p) { return Array.prototype.slice.call((p || document).querySelectorAll(s)); };
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Language: every text sits in index.html twice, once per language. */
  var langBtn = $('#lang');
  function setLang(l, save) {
    root.lang = l; root.dir = l === 'ar' ? 'rtl' : 'ltr';
    langBtn.textContent = l === 'ar' ? 'English' : 'العربية';
    langBtn.lang = l === 'ar' ? 'en' : 'ar';
    document.title = l === 'ar' ? 'LUXORA | منزل ذكي' : 'LUXORA | Smart living';
    $$('[data-label-ar]').forEach(function (e) { e.setAttribute('aria-label', e.getAttribute('data-label-' + l)); });
    $$('[data-alt-ar]').forEach(function (e) { e.alt = e.getAttribute('data-alt-' + l); });
    if (save) try { localStorage.setItem('luxora-lang', l); } catch (e) {}
  }
  setLang(root.lang === 'en' ? 'en' : 'ar');
  langBtn.addEventListener('click', function () { setLang(root.lang === 'ar' ? 'en' : 'ar', true); });

  /* Menu on small screens */
  var menu = $('#menu'), nav = $('#nav');
  function openMenu(o) { menu.setAttribute('aria-expanded', o); nav.classList.toggle('open', o); }
  menu.addEventListener('click', function () { openMenu(menu.getAttribute('aria-expanded') !== 'true'); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) openMenu(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') { openMenu(false); menu.focus(); }
  });

  /* The room: each light is its own picture, added on top of the night one. */
  function press(b, on) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
  function level(box, light, v) { box.style.setProperty('--' + light, v); }
  var hero = $('.hero'), power = $('#power'), sws = $$('.sw'), touched = false, timers = [];
  function lit() { return sws.some(function (b) { return b.getAttribute('aria-pressed') === 'true'; }); }
  function light(b, on) { press(b, on); level(hero, b.dataset.light, on ? 1 : 0); press(power, lit()); hero.classList.toggle('on', lit()); }
  function all(on) {
    timers.forEach(clearTimeout); timers = [];
    press(power, on); hero.classList.toggle('on', on);
    sws.forEach(function (b, i) {
      if (calm || !on) light(b, on); else timers.push(setTimeout(function () { light(b, true); }, i * 420));
    });
  }
  power.addEventListener('click', function () { touched = true; all(power.getAttribute('aria-pressed') !== 'true'); });
  sws.forEach(function (b) {
    b.addEventListener('click', function () {
      touched = true; timers.forEach(clearTimeout); timers = [];
      light(b, b.getAttribute('aria-pressed') !== 'true');
    });
  });
  // Nobody pressed? The house does it, once.
  setTimeout(function () { if (!touched) all(true); }, calm ? 0 : 5000);

  /* One choice out of a group */
  // On small screens the group shows short buttons, and .chosen carries the text of the pressed one.
  function group(buttons, text, pick) {
    function say(b) { text.innerHTML = $('.d', b).innerHTML; }
    buttons.forEach(function (b) {
      b.addEventListener('click', function () { buttons.forEach(function (x) { press(x, x === b); }); say(b); pick(b); });
      if (b.getAttribute('aria-pressed') === 'true') say(b);
    });
  }
  group($$('.ways button'), $('.lock .chosen'), function (b) { $('#lockshot').dataset.way = b.dataset.way; });
  group($$('.hours button'), $('.day .chosen'), function (b) { $('#dayview').dataset.scene = b.dataset.scene; });

  /* Light colour */
  var temp = $('#temp'), bulb = $('#bulb');
  function mix() { bulb.style.setProperty('--cool', temp.value / 100); temp.style.setProperty('--v', temp.value + '%'); }
  temp.addEventListener('input', mix); mix();

  /* Contact, from config.js */
  var c = window.LUXORA || {}, box = $('#contact'), wa = String(c.whatsapp || '').replace(/\D/g, '');
  [[wa && 'https://wa.me/' + wa, 'WhatsApp'], [c.email && 'mailto:' + c.email, c.email], [c.instagram, 'Instagram'], [c.facebook, 'Facebook'], [c.tiktok, 'TikTok']].forEach(function (x) {
    if (!x[0] || !/^(https:|mailto:)/.test(x[0])) return;
    var a = document.createElement('a'); a.href = x[0]; a.textContent = x[1]; box.appendChild(a); box.hidden = false;
  });
})();
