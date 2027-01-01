// Shared by the pages that exist in every language: home, help and updates. draw(c) returns the page's HTML.
window.AeroCamPage = function (up, name, draw, ready) {
  var T = window.AEROCAM_T, X = window.AEROCAM_X, PLAY = 'https://play.google.com/store/apps/details?id=com.arfamigo.aerocam';
  var LANGS = [['en', 'English'], ['zh-TW', '繁體中文'], ['zh-CN', '简体中文'], ['ja', '日本語'], ['ko', '한국어'], ['de', 'Deutsch'], ['fr', 'Français'], ['es', 'Español'], ['vi', 'Tiếng Việt'], ['th', 'ไทย'], ['id', 'Bahasa Indonesia']];
  var SCAN = { en: 'Scan with your phone to open Google Play.', 'zh-TW': '用手機掃描，直接到 Google Play 下載。', 'zh-CN': '用手机扫描，直接到 Google Play 下载。', ja: 'スマホで読み取ると Google Play が開きます。', ko: '휴대폰으로 스캔하면 Google Play가 열립니다.', de: 'Mit dem Handy scannen, um Google Play zu öffnen.', fr: 'Scannez avec votre téléphone pour ouvrir Google Play.', es: 'Escanea con el móvil para abrir Google Play.', vi: 'Quét bằng điện thoại để mở Google Play.', th: 'สแกนด้วยมือถือเพื่อเปิด Google Play', id: 'Pindai dengan ponsel untuk membuka Google Play.' };
  function pick() {
    var q = (location.search.match(/[?&]lang=([\w-]+)/) || [])[1];
    if (q && T[q]) return q;
    try { var saved = localStorage.getItem('aerocam.lang'); if (saved && T[saved]) return saved; } catch (e) {}
    var nav = (navigator.language || 'en').toLowerCase();
    if (nav.indexOf('zh') === 0) return /cn|hans|sg/.test(nav) ? 'zh-CN' : 'zh-TW';
    var s = nav.slice(0, 2); if (s === 'in') s = 'id';
    return T[s] ? s : 'en';
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function map(a, f) { return a.map(f).join(''); }
  var lang = pick(), app = document.getElementById('app');
  function context() {
    var t = {}, k; for (k in T.en) t[k] = T.en[k]; for (k in T[lang]) t[k] = T[lang][k];
    // Pages not translated yet open in another language, and their links say which one.
    var own = !!X[lang], src = own ? lang : lang === 'zh-CN' ? 'zh-TW' : 'en';
    var mark = own ? '' : src === 'en' ? ' (English)' : '（繁體中文）';
    return { t: t, h: X[src].t, lang: lang, src: src, own: own, mark: mark, play: PLAY, up: up, scan: SCAN[lang], news: X.news[lang] || X.news.en, esc: esc, map: map,
      page: function (p) { return up + src + '/' + p; }, self: function (p) { return up + p + '?lang=' + lang; } };
  }
  function render() {
    var c = context(), h = c.h, t = c.t;
    document.documentElement.lang = lang;
    function item(key, href, text) { return '<a href="' + href + '"' + (key === name ? ' aria-current="page"' : '') + '>' + esc(text) + '</a>'; }
    app.innerHTML = '<div class="wrap"><header class="site"><a class="logo" href="' + c.self('') + '"><img src="' + up + 'img/logo.png" alt="" width="40" height="40"><b>AeroCam</b></a>' +
      '<a class="mfind" href="' + c.self('') + '#find">' + esc(h.find) + '</a><button type="button" class="mb" aria-expanded="false" aria-controls="menu">' + esc(h.menu) + '</button>' +
      '<nav id="menu" aria-label="Main">' + item('features', c.page('features/'), (c.own ? h.features : t.navFeatures) + c.mark) + item('cameras', c.page('cameras/'), (c.own ? h.cameras : t.navCameras) + c.mark) +
      item('guides', c.page('guides/'), h.guides + (c.own ? '' : c.mark)) + item('help', c.self('help/'), h.help) + '<a class="dl" href="' + PLAY + '">' + esc(t.navDownload) + '</a>' +
      '<label class="lang"><span class="sr">Language</span><select id="lang">' + map(LANGS, function (l) { return '<option value="' + l[0] + '"' + (l[0] === lang ? ' selected' : '') + '>' + l[1] + '</option>'; }) + '</select></label></nav></header></div>' +
      '<main>' + draw(c) + '</main><footer class="site"><p class="links"><a href="' + c.page('snapbridge/') + '">' + esc(h.compare + c.mark) + '</a><a href="' + c.self('updates/') + '">' + esc(h.updates) + '</a><a href="' + c.self('help/') + '#contact">' + esc(t.navContact) + '</a><a href="' + up + 'privacy.html">' + esc(t.pTitle) + '</a><a href="' + c.self('help/') + '#about">' + esc(t.aTitle) + '</a></p><p>' + esc(t.footer) + '</p></footer>';
    if (ready) ready(c);
  }
  app.addEventListener('change', function (e) {
    if (e.target.id !== 'lang') return;
    lang = e.target.value; try { localStorage.setItem('aerocam.lang', lang); } catch (x) {}
    history.replaceState(null, '', location.pathname + '?lang=' + lang + location.hash); render();
  });
  render();
  // The page is drawn by script, so a link to a section has to be followed here.
  function follow() { var s = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); if (s) s.scrollIntoView({ behavior: 'instant' }); }
  follow(); window.addEventListener('load', follow);
  return render;
};
