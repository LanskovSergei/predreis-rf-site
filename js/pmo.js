(function () {
  'use strict';

  var burger = document.getElementById('homeBurger');
  var mobileNav = document.getElementById('homeMobileNav');
  var closeBtn = document.getElementById('homeMobileClose');
  var scrollTop = document.getElementById('scrollTop');

  if (burger && mobileNav) {
    burger.addEventListener('click', function () {
      mobileNav.classList.add('is-open');
    });
  }

  if (closeBtn && mobileNav) {
    closeBtn.addEventListener('click', function () {
      mobileNav.classList.remove('is-open');
    });
    mobileNav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        mobileNav.classList.remove('is-open');
      });
    });
  }

  if (scrollTop) {
    window.addEventListener('scroll', function () {
      scrollTop.style.display = window.scrollY > 300 ? 'block' : 'none';
    });
    scrollTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
})();
