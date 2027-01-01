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
  function show(group, title, state, next) {
    var g = L.g[group]; hits.textContent = ''; res.textContent = '';
    res.append(el('h3', '', title));
    if (state) res.append(el('p', 'state', state));
    res.append(el('p', 'way', c.way + g.way));
    if (next) res.append(el('p', 'note', c.next));
    var ol = el('ol', 'steps tight'); g.steps.forEach(function (s) { var li = el('li'); li.append(el('p', '', s)); ol.append(li); });
    var p = el('p', 'more'); p.append(link('guides/' + g.guide + '/', c.open)); res.append(ol, p);
  }
  function model(m) { show(m[3] ? 'nowifi' : m[1], 'Nikon ' + m[0], m[2] ? '✓ ' + c.tested : '○ ' + c.untested, m[3]); }
  function search() {
    var q = norm(input.value); hits.textContent = ''; res.textContent = '';
    if (!q) return;
    var list = X.models.filter(function (m) { return norm(m[0]).indexOf(q) >= 0; });
    var exact = list.filter(function (m) { return norm(m[0]) === q; })[0] || (list.length === 1 && list[0]);
    if (exact) return model(exact);
    if (!list.length) { res.append(el('p', '', c.none)); return; }
    hits.append(el('span', 'small', c.which));
    list.slice(0, 8).forEach(function (m) { var b = el('button', 'chip', m[0]); b.type = 'button'; b.onclick = function () { input.value = m[0]; model(m); }; hits.append(b); });
  }
  input.addEventListener('input', search);
  unsure.onclick = function () {
    input.value = ''; res.textContent = ''; hits.textContent = ''; hits.append(el('span', 'small', c.ask));
    c.kinds.forEach(function (k) { var b = el('button', 'chip', k[1]); b.type = 'button'; b.onclick = function () { show(k[0], k[1]); }; hits.append(b); });
  };
};
