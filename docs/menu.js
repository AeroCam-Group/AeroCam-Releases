// The phone menu and the language list, used on every page.
(function () {
  function close() { var n = document.querySelector('nav.open'); if (n) { n.classList.remove('open'); document.querySelector('.mb').setAttribute('aria-expanded', 'false'); } }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.mb');
    if (b) { b.setAttribute('aria-expanded', document.querySelector('header.site nav').classList.toggle('open')); return; }
    if (e.target.closest('nav.open a') || !e.target.closest('nav.open')) close();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); } });
})();
