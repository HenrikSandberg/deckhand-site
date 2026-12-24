// Puts the film from the app's welcome tour behind the hero. It loads after the page itself,
// rests when it is out of sight, and is one still picture for those who want less motion.
(() => {
  const hero = document.querySelector('.hero'), room = document.querySelector('.hero-film'), icon = document.querySelector('.hero-icon');
  if (!room || !window.WebGL2RenderingContext || navigator.connection?.saveData) return;

  const less = matchMedia('(prefers-reduced-motion: reduce)');
  let film = null, inSight = true;

  function show() {
    room.style.top = `${-hero.offsetTop}px`;
    if (!film) return;
    const a = room.getBoundingClientRect(), b = icon.getBoundingClientRect();
    film.show({ page: 'welcome', slot: [0, b.top - a.top, a.width, b.height], still: less.matches, paused: !inSight });
  }

  function load() {
    const frame = document.createElement('iframe');
    frame.src = 'film.html'; frame.title = ''; frame.tabIndex = -1;
    addEventListener('message', event => {
      if (event.source !== frame.contentWindow || event.origin !== location.origin) return;
      if (event.data.film === 'ready') { film = frame.contentWindow.film; show(); room.classList.add('on'); }
      if (event.data.film === 'failed') { film = null; document.documentElement.classList.remove('has-film'); frame.remove(); }
    });
    document.documentElement.classList.add('has-film');
    room.append(frame);
    new IntersectionObserver(([entry]) => { inSight = entry.isIntersecting; show(); }).observe(room);
    new ResizeObserver(show).observe(hero);
    less.addEventListener('change', show);
    // A click on the picture casts a spell.
    hero.addEventListener('click', event => {
      if (event.target.closest('a')) return;
      const a = room.getBoundingClientRect(); film?.tap(event.clientX - a.left, event.clientY - a.top);
    });
  }
  load();
})();
