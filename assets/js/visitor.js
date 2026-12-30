// Two small secrets. Press the (c) sign at the bottom of any page three times, and one of five creatures comes by.
// Press the big heading on the home page three times, or type wiki on any page, and an owl brings a book
(function () {
  // In the order of the rows in assets/dynamic/visitor.png. The owl is the last row
  var visitors = [['Chamelime'], ['Mapanda'], ['Mossloth'], ['Noodragon', 'flies'], ['Cumulark', 'flies'], ['Howlet', 'flies']], OWL = 5;
  var sign = document.getElementById('copysign'), heading = document.querySelector('.hero__content h1'), typed = '';
  if (!sign) return;
  function come(n) {
    if (document.querySelector('.visitor')) return;
    var who = visitors[n], a = document.createElement('a');
    a.className = 'visitor ' + (who[1] || ''); a.href = sign.dataset.to + (n === OWL ? '#one/wiki' : ''); a.setAttribute('aria-label', 'Follow ' + who[0]);
    a.style.backgroundPositionY = -104 * n + 'px';
    document.body.appendChild(a);
    setTimeout(function () { a.classList.add('is-here'); }, 3300); // it has arrived, and rests
  }
  function thrice(el, then) {
    var count = 0, timer;
    el.addEventListener('click', function () {
      clearTimeout(timer); timer = setTimeout(function () { count = 0; }, 2500);
      if (++count === 3) { count = 0; getSelection().removeAllRanges(); then(); }
    });
  }
  thrice(sign, function () { come(Math.floor(Math.random() * OWL)); });
  if (heading) thrice(heading, function () { come(OWL); });
  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    typed = (typed + e.key.toLowerCase()).slice(-4); if (typed === 'wiki') come(OWL);
  });
})();
