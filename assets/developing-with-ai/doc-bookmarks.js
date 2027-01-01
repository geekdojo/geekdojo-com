// Preserve bookmarks to the original reference. Follow only links rendered by Hugo.
function followDocBookmark() {
  const section = document.getElementById(location.hash.slice(1));
  if (section?.classList.contains("moved-doc")) {
    location.replace(section.querySelector("a").href);
  }
}
followDocBookmark();
window.addEventListener("hashchange", followDocBookmark);
