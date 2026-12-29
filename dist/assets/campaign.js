
(() => {
  const reel = document.querySelector('.ef-reel');
  const frames = [...reel.querySelectorAll('img')];
  const nav = reel.querySelector('.ef-nav');
  const [prev, toggle, next] = nav.children;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, timer, playing = !reduce.matches, visible = false;
  function schedule() {
    clearTimeout(timer);
    if (playing && visible && !document.hidden) timer = setTimeout(() => move(1), 6000);
  }
  function move(step) {
    for (let n = 1; n < frames.length; n++) {
      const target = (index + step*n + frames.length) % frames.length;
      const photo = frames[target];
      if (!photo.complete || !photo.naturalWidth) continue;
      frames[index].classList.remove('ef-current');
      frames[index].setAttribute('aria-hidden','true');
      index = target;
      photo.classList.add('ef-current');
      photo.removeAttribute('aria-hidden');
      break;
    }
    schedule();
  }
  function setPlay(value) {
    playing = value;
    toggle.textContent = value ? 'Ⅱ' : '▶';
    toggle.setAttribute('aria-label',value ? 'Pause slideshow' : 'Play slideshow');
    schedule();
  }
  prev.onclick = () => move(-1);
  next.onclick = () => move(1);
  toggle.onclick = () => setPlay(!playing);
  const preference = () => setPlay(!reduce.matches);
  reduce.addEventListener('change', preference);
  document.addEventListener('visibilitychange',schedule);
  const observer = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    schedule();
  });
  observer.observe(reel);
  nav.hidden = false;
  setPlay(playing);
})();
