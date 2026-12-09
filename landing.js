const chapterGrid = document.querySelector('#chapter-grid');
if (chapterGrid) {
  const tiles = [];
  for (let chapter = 1; chapter <= 60; chapter += 1) {
    const number = String(chapter).padStart(2, '0');
    if (chapter === 1) {
      tiles.push(`<a class="chapter-tile is-live" href="chapters/chapter-01.html" aria-label="பாடம் 01, சுய அறிமுகம், இப்போது கிடைக்கிறது"><strong>${number}</strong><small>தொடங்கு</small></a>`);
    } else {
      tiles.push(`<div class="chapter-tile is-upcoming" aria-label="பாடம் ${number}, விரைவில்"><strong>${number}</strong><small>விரைவில்</small></div>`);
    }
  }
  chapterGrid.innerHTML = tiles.join('');
}

const menuToggle = document.querySelector('.landing-menu-toggle');
const landingNav = document.querySelector('#landing-nav');
if (menuToggle && landingNav) {
  menuToggle.addEventListener('click', () => {
    const expanded = menuToggle.getAttribute('aria-expanded') === 'true';
    menuToggle.setAttribute('aria-expanded', String(!expanded));
    landingNav.classList.toggle('is-open', !expanded);
  });
  landingNav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      menuToggle.setAttribute('aria-expanded', 'false');
      landingNav.classList.remove('is-open');
    });
  });
}
