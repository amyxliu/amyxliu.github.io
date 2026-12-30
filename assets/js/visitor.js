// A small secret: press the (c) sign at the bottom of any page three times, and one of five creatures comes by
(function () {
  // In the order of the rows in assets/dynamic/visitor.png
  var visitors = [['Chamelime'], ['Mapanda'], ['Mossloth'], ['Noodragon', 'flies'], ['Cumulark', 'flies']];
  var sign = document.getElementById('copysign'), count = 0, timer;
  if (!sign) return;
  sign.addEventListener('click', function () {
    clearTimeout(timer); timer = setTimeout(function () { count = 0; }, 2500);
    if (++count < 3 || document.querySelector('.visitor')) return;
    var n = Math.floor(Math.random() * visitors.length), who = visitors[n], a = document.createElement('a');
    a.className = 'visitor ' + (who[1] || ''); a.href = sign.dataset.to; a.setAttribute('aria-label', 'Follow ' + who[0]);
    a.style.backgroundPositionY = -104 * n + 'px';
    document.body.appendChild(a);
    setTimeout(function () { a.classList.add('is-here'); }, 3300); // it has arrived, and rests
  });
})();
