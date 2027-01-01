// The phone menu, the button back to the top, and the features page's tab row. Used on every page.
(function () {
  function close() { var n = document.querySelector('nav.open'); if (n) { n.classList.remove('open'); document.querySelector('.mb').setAttribute('aria-expanded', 'false'); } }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.mb');
    if (b) { b.setAttribute('aria-expanded', document.querySelector('header.site nav').classList.toggle('open')); return; }
    if (e.target.closest('nav.open a') || !e.target.closest('nav.open')) close();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); } });
  var TOP = { en: 'Top', 'zh-TW': '回到最上面', 'zh-CN': '回到顶部', ja: 'トップへ', ko: '맨 위로', de: 'Nach oben', fr: 'Haut de page', es: 'Arriba', vi: 'Lên đầu trang', th: 'กลับขึ้นบน', id: 'Ke atas' };
  var b = document.createElement('button'), tabs = [].slice.call(document.querySelectorAll('.tabs a')), now;
  b.type = 'button'; b.className = 'totop'; b.hidden = true; document.body.append(b);
  b.onclick = function () { window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); var l = document.querySelector('.logo'); if (l) l.focus({ preventScroll: true }); };
  function moved() {
    b.hidden = window.scrollY < 700; if (!b.hidden) b.textContent = '↑ ' + (TOP[document.documentElement.lang] || TOP.en);
    if (!tabs.length) return;
    // The tab of the section being read; the last one once the page can't scroll further.
    var here = tabs[0]; tabs.forEach(function (a) { if (document.getElementById(a.hash.slice(1)).getBoundingClientRect().top < 160) here = a; });
    if (window.scrollY > 0 && window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) here = tabs[tabs.length - 1];
    if (here === now) return; now = here;
    tabs.forEach(function (a) { if (a === here) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    here.parentNode.scrollTo({ left: here.offsetLeft - 20 });
  }
  addEventListener('scroll', moved, { passive: true }); addEventListener('resize', moved); moved();
})();
