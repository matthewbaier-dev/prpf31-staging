/* PRPF31.org vision simulations: one slider for side vision loss, checkboxes for added effects. */
(function () {
  var levels = [
    [15, 'Little loss', 'the whole scene is visible'],
    [35, 'Mild loss', 'the edges are dimmer but the traffic is still visible'],
    [65, 'Moderate loss', 'things at the sides are hard or impossible to see'],
    [100, 'Severe loss', 'only a small area straight ahead is visible']
  ];
  Array.prototype.forEach.call(document.querySelectorAll('.sim-scene'), function (scene) {
    var view = scene.querySelector('.sim-view');
    var range = scene.querySelector('.sim-range');
    var level = scene.querySelector('.sim-level');
    if (!view) { return; }
    if (range) {
      var update = function () {
        var v = Number(range.value);
        var r = 6 + 84 * Math.pow(1 - v / 100, 1.5);
        view.style.setProperty('--r', r.toFixed(1) + '%');
        for (var i = 0; i < levels.length; i++) {
          if (v <= levels[i][0]) {
            if (level) { level.textContent = levels[i][1]; }
            range.setAttribute('aria-valuetext', levels[i][1] + ': ' + levels[i][2]);
            break;
          }
        }
      };
      range.addEventListener('input', update);
      update();
    }
    Array.prototype.forEach.call(scene.querySelectorAll('[data-sim-toggle]'), function (box) {
      var target = box.getAttribute('data-sim-scope') === 'scene' ? scene : view;
      var apply = function () { target.classList.toggle('is-' + box.getAttribute('data-sim-toggle'), box.checked); };
      box.addEventListener('change', apply);
      apply();
    });
  });
})();
