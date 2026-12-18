// ファイルを直接開いて投影できるよう、外部通信を行わない。
const slides = [...document.querySelectorAll('.deck > .slide')];
function fit() {
  document.documentElement.style.setProperty('--scale',
    Math.min(innerWidth / 1280, innerHeight / 720));
}
function show(index) {
  const current = slides[Math.min(slides.length - 1, Math.max(0, index))];
  document.querySelector('.current')?.classList.remove('current');
  current.classList.add('current');
  history.replaceState(null, '', '#' + current.id);
}
function jump() {
  show(slides.findIndex(slide => slide.id === location.hash.slice(1)));
}
addEventListener('resize', fit);
addEventListener('hashchange', jump);
addEventListener('keydown', event => {
  if (event.ctrlKey || event.metaKey || event.altKey) return;
  const i = slides.indexOf(document.querySelector('.current'));
  const keys = { ArrowLeft: i - 1, ArrowRight: i + 1, PageUp: i - 1,
    PageDown: i + 1, ' ': i + 1, Home: 0, End: slides.length - 1 };
  if (Object.hasOwn(keys, event.key)) {
    event.preventDefault();
    show(keys[event.key]);
  }
});
fit();
jump();
