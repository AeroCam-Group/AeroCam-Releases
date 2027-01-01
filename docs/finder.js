// "How do I connect my camera?": type a model, get its three steps. Data: home-extra.js.
window.AeroCamFinder = function (box, lang, up, mark) {
  var X = window.AEROCAM_X, L = X[lang], c = L.cam;
  mark = mark || '';
  function norm(s) { return s.toLowerCase().replace(/nikon|[\s_-]/g, '').replace(/iii/g, '3').replace(/ii/g, '2').replace(/mark|mk/g, ''); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function link(path, text) { var a = el('a', '', text + mark); a.href = up + lang + '/' + path; return a; }
  var input = el('input'); input.type = 'search'; input.id = 'model-search'; input.placeholder = c.search; input.setAttribute('aria-label', c.label); input.autocomplete = 'off';
  var hits = el('div', 'jump'), res = el('div', 'res'), foot = el('p', 'under'), unsure = el('button', 'linkb', c.unsure); unsure.type = 'button';
  res.setAttribute('aria-live', 'polite');
  foot.append(link('cameras/#all', c.all), unsure); box.append(input, hits, res, foot);
  // The last answer stays when the language changes or the visitor comes back from a guide.
  function keep(v) { try { v ? sessionStorage.setItem('aerocam.find', v) : sessionStorage.removeItem('aerocam.find'); } catch (e) {} }
  function kept() { try { return sessionStorage.getItem('aerocam.find') || ''; } catch (e) { return ''; } }
  function chip(text, go) { var b = el('button', 'chip', text); b.type = 'button'; b.onclick = go; hits.append(b); }
  function steps(list) { var ol = el('ol', 'steps tight'); list.forEach(function (s) { var li = el('li'); li.append(el('p', '', s)); ol.append(li); }); res.append(ol); }
  function more(a) { var p = el('p', 'more'); p.append(a); res.append(p); }
  function show(group, title, state, next) {
    var g = L.g[group]; hits.textContent = ''; res.textContent = '';
    res.append(el('h3', '', title));
    if (state) res.append(el('p', 'state', state));
    if (next) res.append(el('p', 'note', c.next)); else if (g.answer) res.append(el('p', 'note', g.answer));
    res.append(el('p', 'way', c.way + g.way));
    steps(g.steps); more(link('guides/' + g.guide + '/', c.open));
  }
  function model(m) { show(m[3] ? 'nowifi' : m[1], 'Nikon ' + m[0], m[2] ? '✓ ' + c.tested : '○ ' + c.untested, m[3]); }
  function pick(m) { input.value = m[0]; keep(m[0]); model(m); }
  // Other brands: USB import only. Returns true when the words name one.
  function other(q) {
    if (/iphone|ipad|^ios$/.test(q)) { res.append(el('p', '', c.iphone)); return true; }
    var t = X.others.filter(function (o) { return o[1].some(function (a) { return q.indexOf(a) >= 0; }); })[0];
    if (!t && !/^(sony|canon|fuji|panasonic|lumix|olympus|omsystem|leica|hasselblad|pentax|ricoh|sigma|eos|alpha|α|ilce|xt|xh|xs|xe|xpro|gfx|a[679])/.test(q)) return false;
    res.append(el('h3', '', t ? t[0] : c.otherTitle), el('p', 'state', t ? '✓ ' + c.otherTested : c.otherSome), el('p', 'note', c.otherOnly), el('p', 'way', c.way + L.g.nowifi.way));
    steps(c.otherSteps);
    var a = el('a', '', c.otherHelp); a.href = up + 'help/?lang=' + document.documentElement.lang + '#usb'; more(a);
    return true;
  }
  function near(a, b) { // one letter more, less or different
    if (Math.abs(a.length - b.length) > 1) return false;
    for (var i = 0; i < a.length && a[i] === b[i];) i++;
    return a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
  }
  function search() {
    var q = norm(input.value); hits.textContent = ''; res.textContent = ''; keep(input.value);
    if (!q) return;
    var list = X.models.filter(function (m) { return norm(m[0]).indexOf(q) >= 0; });
    var exact = list.filter(function (m) { return norm(m[0]) === q; })[0] || (list.length === 1 && q.length > 2 && list[0]);
    if (exact) return model(exact);
    if (!list.length && other(q)) return;
    var guess = !list.length;
    if (guess && q.length > 2) list = X.models.filter(function (m) { return near(q, norm(m[0])); }).sort(function (a, b) { return q.indexOf(norm(b[0])) - q.indexOf(norm(a[0])); });
    if (list.length) { hits.append(el('span', 'small', guess ? c.mean : c.which)); list.slice(0, 8).forEach(function (m) { chip(m[0], function () { pick(m); }); }); }
    res.append(el('p', 'small', list.length ? c.notthese : c.none));
  }
  input.addEventListener('input', search);
  function ask() {
    input.value = ''; res.textContent = ''; hits.textContent = ''; hits.append(el('span', 'small', c.ask));
    c.kinds.forEach(function (k) { chip(k[1], function () { keep('#' + k[0]); show(k[0], k[1]); }); });
  }
  unsure.onclick = ask;
  var was = kept(), kind = was[0] === '#' && c.kinds.filter(function (k) { return k[0] === was.slice(1); })[0];
  if (kind) show(kind[0], kind[1]); else if (was && was[0] !== '#') { input.value = was; search(); }
};
