/* The sign-up form. With no address in data-endpoint it runs as a preview and sends nothing. */
(function () {
  function $(id) { return document.getElementById(id); }
  var form = $('signup'), more = $('more'), errors = $('errors'), endpoint = form.getAttribute('data-endpoint'), preview = !endpoint, token = '';
  if (preview) { $('preview-note').hidden = false; $('thanks-preview').hidden = false; $('thanks-live').hidden = true; }

  var country = $('country'), stateField = $('state-field'), state = $('state');
  function syncState() {
    var us = country.value === 'US';
    stateField.hidden = !us; state.required = us;
    if (!us) { state.value = ''; }
  }
  country.addEventListener('change', syncState); syncState();

  function picked(name) { var el = form.querySelector('[name="' + name + '"]:checked'); return el ? el.value : ''; }
  function problems() {
    var list = [];
    if (!form.email.value.trim()) { list.push(['email', 'Enter your email address.']); }
    else if (!form.email.checkValidity() || !/\S+@\S+\.\S+/.test(form.email.value)) { list.push(['email', 'Check your email address. It should look like name@example.com.']); }
    if (!picked('connection')) { list.push(['connection', 'Choose your connection to PRPF31.']); }
    if (!country.value) { list.push(['country', 'Choose where you live.']); }
    if (country.value === 'US' && !state.value) { list.push(['state', "Choose your state, or \u201cI'd prefer not to say\u201d."]); }
    if (!picked('news') && !picked('research') && !picked('map')) { list.push(['choices', 'Choose at least one thing we may do.']); }
    if (!picked('adult')) { list.push(['agree', 'Confirm that you are 18 or over.']); }
    if (!picked('consent')) { list.push(['agree', 'Tick the box to agree, so that we may keep your answers.']); }
    return list;
  }
  function clear() {
    errors.hidden = true; errors.textContent = '';
    Array.prototype.forEach.call(form.querySelectorAll('.field-error'), function (p) { p.remove(); });
    Array.prototype.forEach.call(form.querySelectorAll('[aria-invalid]'), function (el) { el.removeAttribute('aria-invalid'); });
    Array.prototype.forEach.call(form.querySelectorAll('.has-error'), function (el) { el.classList.remove('has-error'); });
  }
  function focusField(id) {
    var el = $(id), target = /FIELDSET/.test(el.tagName) ? el.querySelector('input:not(:checked)') : el;
    target.focus(); el.scrollIntoView({ block: 'center' });
  }
  function show(list) {
    var h = document.createElement('p'), ul = document.createElement('ul');
    h.className = 'errors-title'; h.textContent = list.length === 1 ? 'One thing needs your attention' : list.length + ' things need your attention';
    list.forEach(function (item) {
      var li = document.createElement('li'), a = document.createElement('a'), el = $(item[0]), box = el.closest('.field'), p = document.createElement('p');
      a.href = '#' + item[0]; a.textContent = item[1];
      a.addEventListener('click', function (e) { e.preventDefault(); focusField(item[0]); });
      li.appendChild(a); ul.appendChild(li);
      p.className = 'field-error'; p.textContent = item[1]; box.appendChild(p); box.classList.add('has-error');
      if (!/FIELDSET/.test(el.tagName)) { el.setAttribute('aria-invalid', 'true'); }
    });
    errors.appendChild(h); errors.appendChild(ul); errors.hidden = false; errors.focus();
  }
  function values(f) {
    var o = {};
    new FormData(f).forEach(function (v, k) { o[k] = String(v).trim(); });
    return o;
  }
  function send(data) {
    if (preview) { return Promise.resolve({ ok: true }); }
    return fetch(endpoint, { method: 'POST', body: JSON.stringify(data) }).then(function (r) { return r.json(); });
  }
  function busy(f, on) { var b = f.querySelector('[type="submit"]'); b.disabled = on; }
  function failed(f, message) { clear(); busy(f, false); if (f === form) { errors.textContent = message; errors.hidden = false; errors.focus(); } else { finish(); } }
  function finish() { more.hidden = true; $('finished').hidden = false; $('finished').focus(); }

  form.addEventListener('submit', function (e) {
    e.preventDefault(); clear();
    var list = problems();
    if (list.length) { show(list); return; }
    busy(form, true);
    send(Object.assign({ step: 'signup' }, values(form))).then(function (r) {
      if (!r || !r.ok) { throw new Error('refused'); }
      token = r.token || '';
      form.hidden = true; $('preview-note').hidden = true; $('thanks').hidden = false; $('thanks').focus();
      $('join').scrollIntoView();
    }).catch(function () { failed(form, "Your sign-up didn't go through. Please try again, or email hello@prpf31.org."); });
  });
  more.addEventListener('submit', function (e) {
    e.preventDefault(); busy(more, true);
    send(Object.assign({ step: 'more', token: token }, values(more))).then(finish).catch(finish);
  });
  $('skip-more').addEventListener('click', finish);
})();
