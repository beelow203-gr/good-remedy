/* Readiness checklist: answers stay in the page. No storage, no network. */
(function () {
  var form = document.querySelector('[data-readiness]');
  if (!form) return;
  var items = Array.prototype.slice.call(form.querySelectorAll('[data-question]'));
  var out = document.querySelector('[data-readiness-result]');
  var progress = document.querySelector('[data-readiness-progress]');

  function answer(item) {
    var checked = item.querySelector('input:checked');
    return checked ? checked.value : '';
  }

  function li(item, prefix) {
    var el = document.createElement('li');
    var strong = document.createElement('strong');
    strong.textContent = item.getAttribute('data-number') + '. ' + item.getAttribute('data-label') + (prefix ? ' (' + prefix + ')' : '');
    el.appendChild(strong);
    el.appendChild(document.createTextNode(' ' + item.getAttribute('data-action')));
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

  function update() {
    var unanswered = [], critical = [], other = [], answered = 0;
    items.forEach(function (item) {
      var a = answer(item);
      if (!a) { unanswered.push(item); return; }
      answered += 1;
      if (a === 'notyet' || a === 'unsure') {
        var label = a === 'notyet' ? 'not yet' : 'unsure';
        (item.hasAttribute('data-critical') ? critical : other).push(li(item, label));
      }
    });
    progress.textContent = answered + ' of ' + items.length + ' answered';
    var heading, text;
    if (unanswered.length) {
      heading = 'Assessment incomplete.';
      text = 'Finish the questions or use the partial action list.';
    } else if (critical.length) {
      heading = 'Important prerequisites or release decisions remain unresolved.';
      text = 'Resolve these first. The response should not be treated as ready for submission while they are open.';
    } else if (other.length) {
      heading = 'Preparation work remains.';
      text = 'The actions below identify the missing coordination, evidence or response work.';
    } else {
      heading = 'Your answers identify no outstanding checklist items.';
      text = 'Confirm the exact response against the solicitation with your authorized reviewers before submitting.';
    }
    out.innerHTML = '';
    var h = document.createElement('h2'); h.textContent = heading; out.appendChild(h);
    var p = document.createElement('p'); p.textContent = text; out.appendChild(p);
    [list('Resolve first', critical), list('Preparation work', other),
     list('Not yet answered', unanswered.map(function (i) { return li(i, ''); }))].forEach(function (n) { if (n) out.appendChild(n); });
    var note = document.createElement('p');
    note.className = 'readiness-note';
    note.textContent = 'This reflects your own answers only. Items listed as open stay open until they are resolved, and the final completeness check and release decision still apply. It is not a compliance or submission approval.';
    out.appendChild(note);
  }

  form.addEventListener('change', update);
  form.addEventListener('reset', function () { window.setTimeout(update, 0); });
  var print = document.querySelector('[data-readiness-print]');
  if (print) print.addEventListener('click', function () { window.print(); });
  update();
})();
