/* Fills the community map from assets/community-map.json. That file holds totals only, never people. */
(function () {
  var names = JSON.parse(document.getElementById('map-names').textContent);
  function $(id) { return document.getElementById(id); }
  function level(n) { return n >= 50 ? 4 : n >= 25 ? 3 : n >= 10 ? 2 : 1; }

  function draw(mapId, readId, tableId, label, counts, rest, dict, min) {
    var map = $(mapId), read = $(readId), rows = [];
    Object.keys(counts).forEach(function (c) {
      if (!dict[c] || counts[c] < min) { return; }
      rows.push([dict[c], counts[c]]);
      Array.prototype.forEach.call(map.querySelectorAll('[data-c="' + c + '"]'), function (el) {
        el.classList.add('lvl' + level(counts[c]));
      });
    });
    rows.sort(function (a, b) { return b[1] - a[1] || a[0].localeCompare(b[0]); });
    Object.keys(rest || {}).forEach(function (k) { rows.push([k, rest[k]]); });

    var table = document.createElement('table'); table.className = 'map-table';
    var cap = table.createCaption(); cap.textContent = label;
    var head = table.createTHead().insertRow();
    ['Place', 'Sign-ups'].forEach(function (t) { var th = document.createElement('th'); th.scope = 'col'; th.textContent = t; head.appendChild(th); });
    var body = table.createTBody();
    rows.forEach(function (r) {
      var tr = body.insertRow(), th = document.createElement('th');
      th.scope = 'row'; th.textContent = r[0]; tr.appendChild(th);
      tr.insertCell().textContent = r[1].toLocaleString('en');
    });
    $(tableId).appendChild(table);

    function show(e) {
      var el = e.target.closest('[data-c]'), old = map.querySelector('.on');
      if (old) { old.classList.remove('on'); }
      if (!el) { return; }
      var c = el.getAttribute('data-c'), n = counts[c];
      el.classList.add('on');
      read.textContent = dict[c] + ': ' + (n >= min ? n.toLocaleString('en') : 'fewer than ' + min + ' or none');
    }
    map.addEventListener('pointermove', show);
    map.addEventListener('click', show);
  }

  fetch('/assets/community-map.json').then(function (r) { if (!r.ok) { throw new Error(r.status); } return r.json(); }).then(function (d) {
    var min = d.minimum || 5;
    if (d.sample) {
      $('sample-note').hidden = false;
      Array.prototype.forEach.call(document.querySelectorAll('.sample-tag'), function (t) { t.hidden = false; });
    }
    var total = $('map-total'), strong = document.createElement('strong');
    strong.textContent = d.total.toLocaleString('en');
    total.appendChild(strong); total.appendChild(document.createTextNode(' people and families counted so far'));
    total.hidden = false;
    draw('map-world', 'read-world', 'table-world', 'Sign-ups by country', d.countries, d.elsewhere, names.countries, min);
    draw('map-us', 'read-us', 'table-us', 'Sign-ups by US state', d.states, d.elsewhereUS, names.states, min);
    $('map-date').textContent = 'Numbers updated ' + new Date(d.updated + 'T12:00:00').toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }) + '.';
  }).catch(function () {
    $('table-world').textContent = "The numbers didn't load. Please try again later.";
  });
})();
