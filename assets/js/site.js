(function () {
  // Old WordPress search links (/?s=tacos) go to the new search page
  if (location.pathname === '/' && /[?&]s=/.test(location.search)) {
    location.replace('/search/' + location.search.replace(/([?&])s=/, '$1q='));
    return;
  }
  // Mobile menu: shows the sidebar (recent recipes, categories, tags)
  var btn = document.querySelector('.menu-btn');
  var side = document.getElementById('sidebar');
  if (btn && side) {
    btn.addEventListener('click', function () {
      var open = side.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) side.scrollIntoView({ behavior: 'smooth' });
    });
  }

  // Homepage tabs: Latest / Featured / Popular
  var tabs = document.querySelectorAll('.tab[role="tab"]');
  tabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
    });
  });

  // Recipe photo gallery
  var main = document.querySelector('.gallery-main');
  document.querySelectorAll('.gallery-thumbs button').forEach(function (b, _, all) {
    b.addEventListener('click', function () {
      main.src = b.getAttribute('data-full');
      all.forEach(function (x) { x.removeAttribute('aria-current'); });
      b.setAttribute('aria-current', 'true');
    });
  });

  // Print button on recipes (kept out of inline onclick for the Content-Security-Policy)
  document.querySelectorAll('[data-print]').forEach(function (b) {
    b.addEventListener('click', function () { window.print(); });
  });

  // AdSense: fill each ad slot (kept out of an inline script for the Content-Security-Policy)
  document.querySelectorAll('ins.adsbygoogle').forEach(function () {
    (window.adsbygoogle = window.adsbygoogle || []).push({});
  });

  // Search page (also handles old WordPress ?s= links)
  var results = document.getElementById('search-results');
  if (results) {
    var params = new URLSearchParams(location.search);
    var q = (params.get('q') || params.get('s') || '').trim();
    var input = document.getElementById('q');
    var status = document.getElementById('search-status');
    if (input) input.value = q;
    if (!q) return;
    status.textContent = 'Searching…';
    fetch('/index.json').then(function (r) { return r.json(); }).then(function (items) {
      var words = q.toLowerCase().split(/\s+/).filter(Boolean);
      var hits = items.map(function (it) {
        var t = it.t.toLowerCase(), k = it.k.toLowerCase(), b = it.b.toLowerCase(), score = 0;
        for (var i = 0; i < words.length; i++) {
          var w = words[i], s = 0;
          if (t.indexOf(w) > -1) s += 10;
          if (k.indexOf(w) > -1) s += 5;
          if (b.indexOf(w) > -1) s += 1;
          if (!s) return null;
          score += s;
        }
        return { it: it, score: score };
      }).filter(Boolean).sort(function (a, b) { return b.score - a.score; });
      status.textContent = hits.length + ' recipe' + (hits.length === 1 ? '' : 's') + ' found for “' + q + '”';
      results.innerHTML = '';
      hits.forEach(function (h) {
        var it = h.it, a = document.createElement('article');
        a.className = 'card';
        a.innerHTML = '<a class="card-img" href="" tabindex="-1" aria-hidden="true"><img alt="" loading="lazy" width="600" height="450"></a>' +
          '<div class="card-body"><h2 class="card-title"><a href=""></a></h2><div class="meta"></div></div>';
        a.querySelectorAll('a').forEach(function (l) { l.href = it.u; });
        if (it.i) a.querySelector('img').src = it.i; else a.querySelector('.card-img').remove();
        a.querySelector('.card-title a').textContent = it.t;
        a.querySelector('.meta').textContent = it.m;
        results.appendChild(a);
      });
    }).catch(function () { status.textContent = 'Search is unavailable right now.'; });
  }
})();
