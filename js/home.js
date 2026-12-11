(function () {
  'use strict';

  var burger = document.querySelector('.home-burger');
  var nav = document.querySelector('.home-nav');

  if (burger && nav) {
    burger.addEventListener('click', function () {
      nav.classList.toggle('is-open');
      burger.classList.toggle('is-active');
    });
  }

  var track = document.querySelector('.home-articles__track');
  var prevBtn = document.querySelector('.home-articles__prev');
  var nextBtn = document.querySelector('.home-articles__next');

  if (track && prevBtn && nextBtn) {
    var index = 0;

    function getVisibleCount() {
      if (window.innerWidth <= 768) return 1;
      if (window.innerWidth <= 992) return 2;
      return 3;
    }

    function updateSlider() {
      var cards = track.querySelectorAll('.home-article-card');
      var visible = getVisibleCount();
      var maxIndex = Math.max(0, cards.length - visible);

      if (index > maxIndex) index = maxIndex;

      var card = cards[0];
      if (!card) return;

      var gap = 24;
      var offset = index * (card.offsetWidth + gap);
      track.style.transform = 'translateX(-' + offset + 'px)';

      prevBtn.disabled = index === 0;
      nextBtn.disabled = index >= maxIndex;
    }

    prevBtn.addEventListener('click', function () {
      if (index > 0) {
        index--;
        updateSlider();
      }
    });

    nextBtn.addEventListener('click', function () {
      var cards = track.querySelectorAll('.home-article-card');
      var visible = getVisibleCount();
      var maxIndex = Math.max(0, cards.length - visible);
      if (index < maxIndex) {
        index++;
        updateSlider();
      }
    });

    window.addEventListener('resize', updateSlider);
    updateSlider();
  }
})();
