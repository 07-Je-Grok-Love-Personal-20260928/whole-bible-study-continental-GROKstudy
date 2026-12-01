(() => {
  const story = document.querySelector('[data-doc-story]');
  if (!story) return;
  const choices = [...story.querySelectorAll('[data-story-index]')];
  const places = [...story.querySelectorAll('.doc-place')];
  const pins = [...story.querySelectorAll('.doc-pin')];
  const play = story.querySelector('.doc-play');
  let current = 0;
  let timer = 0;

  function show(index) {
    current = index;
    choices.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
    places.forEach((place, i) => { place.hidden = i !== index; });
    pins.forEach((pin, i) => pin.classList.toggle('on', i === index));
  }

  function stop() {
    clearInterval(timer);
    timer = 0;
    play.textContent = '▷ 播放四站';
    play.setAttribute('aria-pressed', 'false');
  }

  play.addEventListener('click', () => {
    if (timer) return stop();
    show(0);
    play.textContent = 'Ⅱ 暂停';
    play.setAttribute('aria-pressed', 'true');
    timer = setInterval(() => current === choices.length - 1 ? stop() : show(current + 1), 2800);
  });
  choices.forEach((button, i) => button.addEventListener('click', () => { stop(); show(i); }));
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  new IntersectionObserver(entries => {
    if (!entries[0].isIntersecting) stop();
  }).observe(story);
  show(0);
})();
