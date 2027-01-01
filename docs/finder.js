// "Does it work with your camera?": used on the home page and the cameras page. Data: home-extra.js.
window.AeroCamFinder = function (box, lang, up) {
  var X = window.AEROCAM_X, L = X[lang], c = L.cam, picked = 'Zf', query = '';
  function norm(s) { return s.toLowerCase().replace(/nikon|[\s_-]/g, '').replace(/iii/g, '3').replace(/ii/g, '2').replace(/mark|mk/g, ''); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  var input = el('input'); input.type = 'search'; input.placeholder = c.search; input.setAttribute('aria-label', c.search); input.autocomplete = 'off';
  var chips = el('div', 'jump'), res = el('div', 'res'); res.setAttribute('aria-live', 'polite');
  box.append(input, chips, res);
  function draw() {
    var q = norm(query), list = X.models.filter(function (m) { return norm(m[0]).indexOf(q) >= 0; });
    var exact = list.filter(function (m) { return norm(m[0]) === q; })[0];
    if (exact) picked = exact[0]; else if (q && list.length && !list.some(function (m) { return m[0] === picked; })) picked = list[0][0];
    chips.textContent = '';
    list.forEach(function (m) {
      var b = el('button', 'chip', m[0]); b.type = 'button'; b.setAttribute('aria-pressed', m[0] === picked);
      b.onclick = function () { picked = m[0]; query = input.value = ''; draw(); }; chips.append(b);
    });
    res.textContent = '';
    if (!list.length) { res.append(el('p', 'muted', c.none)); return; }
    var m = X.models.filter(function (x) { return x[0] === picked; })[0], g = L.g[m[1]];
    var h = el('h3', '', 'Nikon ' + m[0]); h.append(el('span', 'tag' + (m[2] ? ' ok' : ''), m[2] ? c.tested : c.untested)); res.append(h);
    var dl = el('dl');
    [[c.how, g[1]], [c.remote, g[2]]].forEach(function (r) { dl.append(el('dt', '', r[0]), el('dd', '', r[1])); });
    var a = el('a', '', g[4]), dd = el('dd'); a.href = up + lang + '/guides/' + g[3] + '/'; dd.append(a); dl.append(el('dt', '', c.start), dd); res.append(dl);
    if (m[3]) { var n = el('p', 'note', c.next); n.style.marginTop = '14px'; res.append(n); }
  }
  input.addEventListener('input', function () { query = input.value; draw(); });
  draw();
};
