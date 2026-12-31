// Ordinary watch links work without scripts. Load a player only on request.
const film = document.querySelector('#founder-film');
const cover = film.querySelector('.film-cover');
const player = document.createElement('iframe');
player.title = film.querySelector('figcaption').textContent;
player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
player.allowFullscreen = true;
player.referrerPolicy = 'strict-origin-when-cross-origin';

for (const link of document.querySelectorAll('[data-film-src]')) {
  link.addEventListener('click', event => {
    if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    player.src = link.dataset.filmSrc;
    if (!player.isConnected) cover.replaceWith(player);
    if (link !== cover) film.scrollIntoView({ block: 'center' });
    player.focus({ preventScroll: true });
  });
}
