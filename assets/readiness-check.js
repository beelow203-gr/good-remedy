/* Readiness and assessment checklists: answers stay in the page. No storage, no network.
   Copy comes from data-* attributes on the form, so each checklist is configured in the content inventory. */
(function () {
  var form = document.querySelector('[data-readiness]');
  if (!form) return;
  var items = Array.prototype.slice.call(form.querySelectorAll('[data-question]'));
  var out = document.querySelector('[data-readiness-result]');
  var progress = document.querySelector('[data-readiness-progress]');
  var copy = function (name) { return form.getAttribute('data-copy-' + name) || ''; };

  function answer(item) {
    var checked = item.querySelector('input:checked');
    return checked ? checked.value : '';
  }

  function li(item, status) {
    var el = document.createElement('li');
    var strong = document.createElement('strong');
    var label = status ? copy('status-' + status) : '';
    strong.textContent = item.getAttribute('data-number') + '. ' + item.getAttribute('data-label') + (label ? ' (' + label + ')' : '');
    el.appendChild(strong);
    var action = status ? (item.getAttribute('data-action-' + status) || item.getAttribute('data-action')) : item.getAttribute('data-action');
    el.appendChild(document.createTextNode(' ' + action));
    return el;
  }

  function list(title, nodes) {
    if (!nodes.length) return null;
    var wrap = document.createElement('div');
    var h = document.createElement('h3');
    h.textContent = title;
    var ul = document.createElement('ul');
    ul.className = 'plain-list';
    nodes.forEach(function (n) { ul.appendChild(n); });
    wrap.appendChild(h);
    wrap.appendChild(ul);
    return wrap;
  }

  function para(text, className) {
    if (!text) return null;
    var p = document.createElement('p');
    if (className) p.className = className;
    p.textContent = text;
    return p;
  }

  function update() {
    var unanswered = [], critical = [], other = [], answered = 0;
    items.forEach(function (item) {
      var a = answer(item);
      if (!a) { unanswered.push(item); return; }
      answered += 1;
      if (a === 'notyet' || a === 'unsure') (item.hasAttribute('data-critical') ? critical : other).push(li(item, a));
    });
    progress.textContent = answered + ' of ' + items.length + ' answered';
    var heading, text, extra = '';
    if (unanswered.length) {
      heading = copy('incomplete-heading'); text = copy('incomplete-text');
      if (critical.length) extra = copy('incomplete-critical');
    } else if (critical.length) {
      heading = copy('critical-heading'); text = copy('critical-text');
    } else if (other.length) {
      heading = copy('other-heading'); text = copy('other-text');
    } else {
      heading = copy('clear-heading'); text = copy('clear-text');
    }
    out.innerHTML = '';
    var h = document.createElement('h2'); h.textContent = heading; out.appendChild(h);
    [para(text), para(extra),
     list(copy('critical-list'), critical), list(copy('other-list'), other),
     list(copy('unanswered-list'), unanswered.map(function (i) { return li(i, ''); })),
     para(copy('note'), 'readiness-note')].forEach(function (n) { if (n) out.appendChild(n); });
  }

  form.addEventListener('change', update);
  form.addEventListener('reset', function () { window.setTimeout(update, 0); });
  var print = document.querySelector('[data-readiness-print]');
  if (print) print.addEventListener('click', function () { window.print(); });
  update();
})();
