// Scale fixed 960×540 slides to their .stage width. Shared by index.html and example-deck.html.
(function () {
  var stages = document.querySelectorAll('.stage');
  function fit(stage) { stage.style.setProperty('--s', Math.min(1, stage.clientWidth / 960)); }
  stages.forEach(function (s) { s.classList.add('scaled'); fit(s); });
  if ('ResizeObserver' in window) {
    var ro = new ResizeObserver(function (entries) { entries.forEach(function (e) { fit(e.target); }); });
    stages.forEach(function (s) { ro.observe(s); });
  }
})();
