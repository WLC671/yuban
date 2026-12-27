/* 语伴官网 · 小交互：顶栏滚动态、截图灯箱 */
(function () {
  'use strict';

  /* 顶栏：滚动后加一条细边与阴影 */
  var nav = document.getElementById('nav');
  function onScroll() {
    if (nav) nav.classList.toggle('scrolled', (window.scrollY || 0) > 8);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* 截图带：左右翻页按钮 */
  var film = document.querySelector('.film');
  var prevBtn = document.getElementById('filmPrev');
  var nextBtn = document.getElementById('filmNext');
  if (film && prevBtn && nextBtn) {
    function step() { return Math.max(280, Math.round(film.clientWidth * 0.72)); }
    prevBtn.addEventListener('click', function () { film.scrollBy({ left: -step(), behavior: 'smooth' }); });
    nextBtn.addEventListener('click', function () { film.scrollBy({ left: step(), behavior: 'smooth' }); });
  }

  /* 截图灯箱 */
  var lb = document.getElementById('lightbox');
  if (!lb) return;
  var lbImg = lb.querySelector('img');
  var lbCap = lb.querySelector('.cap');
  var lbClose = lb.querySelector('.x');

  function openLb(src, alt, cap) {
    lbImg.src = src;
    lbImg.alt = alt || '';
    lbCap.textContent = cap || '';
    lb.classList.add('open');
    lb.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }
  function closeLb() {
    lb.classList.remove('open');
    lb.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    lbImg.removeAttribute('src');
  }

  document.addEventListener('click', function (e) {
    var fig = e.target && e.target.closest ? e.target.closest('.film figure') : null;
    if (fig) {
      var img = fig.querySelector('img');
      if (!img) return;
      openLb(img.currentSrc || img.src, img.alt, fig.getAttribute('data-cap') || '');
      return;
    }
    if (lb.classList.contains('open')) closeLb();
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && lb.classList.contains('open')) closeLb();
  });

  /* 防止关闭按钮的空 anchor 行为影响 */
  if (lbClose) {
    lbClose.addEventListener('click', function (e) { e.stopPropagation(); closeLb(); });
  }
})();
