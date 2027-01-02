(function () {
  'use strict';
  var root = document.documentElement;
  var $ = function (s, p) { return (p || document).querySelector(s); };
  var $$ = function (s, p) { return Array.prototype.slice.call((p || document).querySelectorAll(s)); };
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Language: every text sits in the page twice, once per language. */
  var langBtn = $('#lang'), country = root.dataset.country, title = $('title'), titles = { ar: title.textContent, en: title.dataset.en };
  function keep(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function words(e) { return $('[lang=' + root.lang + ']', e).textContent; }
  function setLang(l, save) {
    root.lang = l; root.dir = l === 'ar' ? 'rtl' : 'ltr';
    langBtn.textContent = l === 'ar' ? 'English' : 'العربية';
    langBtn.lang = l === 'ar' ? 'en' : 'ar';
    document.title = titles[l];
    $$('[data-label-ar]').forEach(function (e) { e.setAttribute('aria-label', e.getAttribute('data-label-' + l)); });
    $$('[data-alt-ar]').forEach(function (e) { e.alt = e.getAttribute('data-alt-' + l); });
    if (save) keep('luxora-lang', l);
  }
  setLang(root.lang === 'en' ? 'en' : 'ar');
  langBtn.addEventListener('click', function () { setLang(root.lang === 'ar' ? 'en' : 'ar', true); match(); });

  /* Country: a visitor's own pick is remembered and wins over the time zone. */
  $$('[data-pick]').forEach(function (a) { a.addEventListener('click', function () { keep('luxora-country', a.dataset.pick); }); });
  if ($('#stay')) $('#stay').addEventListener('click', function () { keep('luxora-country', country); root.classList.remove('elsewhere'); });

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

  /* Which lock fits: the answers pick the texts that show, and fill the message. */
  var door = $('#door'), box2 = $('#match'), mm = $('#mm'), msg = $('#msg'), copied = $('#copied');
  function part(k) { return words($('[data-p=' + k + ']')); }
  function match() {
    var type = $('[name=type]:checked', door), away = $('[name=away]:checked', door), n = mm.validity.valid && mm.value ? +mm.value : null;
    var size = n === null ? 'none' : n >= 35 && n <= 55 ? 'ok' : 'check';
    box2.dataset.type = type.value;
    $$('.answer [data-for]').forEach(function (e) { e.hidden = e.dataset.for !== type.value; });
    $$('[data-mm]', box2).forEach(function (e) { e.hidden = e.dataset.mm !== size; });
    $$('.n', box2).forEach(function (e) { e.textContent = n; });
    $('[data-away]', box2).hidden = away.value !== 'yes';
    msg.textContent = [part('hi'), part('door') + ': ' + words(type.parentNode), part('thick') + ': ' + (n === null ? part('unknown') : n + ' ' + part('unit')),
      part('away') + ': ' + words(away.parentNode), part('lock') + ': ' + words($('.answer div[data-for=' + type.value + '] h3'))].join('\n');
    $$('#go a').forEach(function (a) { a.href = a.dataset.to + '?text=' + encodeURIComponent(msg.textContent); });
    copied.textContent = '';
  }
  door.addEventListener('input', match); door.addEventListener('change', match);
  door.addEventListener('submit', function (e) { e.preventDefault(); });
  $('#copy').addEventListener('click', function () {
    function no() { copied.textContent = part('manual'); }
    try { navigator.clipboard.writeText(msg.textContent).then(function () { copied.textContent = part('done'); }, no); } catch (e) { no(); }
  });

  /* Contact, from config.js: each country page shows its own number, the general page shows both. */
  var c = window.LUXORA || {}, box = $('#contact'), links = [], flag = { eg: ' مصر Egypt', ae: ' الإمارات UAE' };
  (country === 'all' ? ['eg', 'ae'] : [country]).forEach(function (k) {
    var d = c[k] || {}, wa = String(d.whatsapp || '').replace(/\D/g, '');
    if (wa) {
      var name = 'WhatsApp' + (country === 'all' ? flag[k] : ''), a = document.createElement('a');
      links.push(['https://wa.me/' + wa, name]);
      a.dataset.to = 'https://wa.me/' + wa; a.textContent = name; a.target = '_blank'; a.rel = 'noopener'; $('#go').prepend(a);
    }
    if (d.email) links.push(['mailto:' + d.email, d.email]);
  });
  links.concat([[c.instagram, 'Instagram'], [c.facebook, 'Facebook'], [c.tiktok, 'TikTok']]).forEach(function (x) {
    if (!x[0] || !/^(https:|mailto:)/.test(x[0])) return;
    var a = document.createElement('a'); a.href = x[0]; a.textContent = x[1]; box.appendChild(a); box.hidden = false;
  });
  match();
})();
