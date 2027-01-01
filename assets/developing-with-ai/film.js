// Ordinary watch links work without scripts. Load a player only on request.
const film = document.querySelector('#founder-film');
const cover = film.querySelector('.film-cover');
const player = document.createElement('iframe');
player.title = film.querySelector('figcaption').textContent;
player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
player.allowFullscreen = true;
player.referrerPolicy = 'strict-origin-when-cross-origin';

cover.addEventListener('click', event => {
  if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  player.src = cover.dataset.filmSrc;
  cover.replaceWith(player);
  player.focus({ preventScroll: true });
});

// Stop inline playback when a reader opens the film or a chapter in a new tab.
for (const link of document.querySelectorAll('.film-chapter, .film-watch')) {
  link.addEventListener('click', () => {
    if (player.isConnected) player.replaceWith(cover);
  });
}
