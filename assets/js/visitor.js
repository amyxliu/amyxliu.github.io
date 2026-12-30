// A small secret: press the (c) sign at the bottom of any page three times
(function () {
  var sign = document.getElementById('copysign'), count = 0, timer;
  if (!sign) return;
  sign.addEventListener('click', function () {
    clearTimeout(timer); timer = setTimeout(function () { count = 0; }, 2500);
    if (++count < 3 || document.querySelector('.visitor')) return;
    var a = document.createElement('a');
    a.className = 'visitor'; a.href = sign.dataset.to; a.setAttribute('aria-label', 'Follow the little fox');
    document.body.appendChild(a);
    setTimeout(function () { a.classList.add('is-here'); }, 3300); // it has arrived, and sits down
  });
})();
