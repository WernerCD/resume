/* Resume theme toggle v1 (same pattern as TravelPlans theme.js, no service worker): one key, resume.theme.
   Also wires the Print button (the print stylesheet hides menus and footer). */
(function () {
  var KEY = 'resume.theme';
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } }
  var t = get(KEY);
  if (t === 'dark' || t === 'light') document.documentElement.dataset.theme = t;
  var btn = document.getElementById('themeBtn');
  if (btn) btn.addEventListener('click', function () {
    var cur = document.documentElement.dataset.theme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    var next = cur === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    set(KEY, next);
  });
  var pr = document.getElementById('printBtn');
  if (pr) pr.addEventListener('click', function () { window.print(); });
})();
