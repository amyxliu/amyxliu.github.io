// Counts clicks for the visitor stats (GoatCounter). Each one shows up in the
// GoatCounter dashboard as an "event", next to the page views:
//   buy: ...     a Buy button (page, and the piece if it has a title)
//   photo: ...   a photo opened in the pop-up viewer
//   link: ...    a link to another website (Instagram, CV, Ko-fi, ...)
(function () {
  function count(path, title) {
    if (window.goatcounter && window.goatcounter.count) {
      window.goatcounter.count({ path: path, title: title || path, event: true });
    }
  }
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target : null;
    if (!el) return;
    var buy = el.closest('.art-buy a');
    if (buy) {
      var piece = buy.closest('.piece');
      var name = piece && piece.querySelector('.piece__title');
      count('buy: ' + location.pathname + (name ? ' ' + name.textContent.trim() : ''), buy.href);
      return;
    }
    var photo = el.closest('.gallery__item a');
    if (photo) {
      count('photo: ' + photo.getAttribute('href'), document.title);
      return;
    }
    var link = el.closest('a[href]');
    if (link && link.hostname && link.hostname !== location.hostname) {
      count('link: ' + link.hostname + link.pathname.replace(/\/$/, ''), link.textContent.trim());
    }
  }, true);
})();
