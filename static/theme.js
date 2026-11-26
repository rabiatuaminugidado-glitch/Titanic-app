(() => {
  const root = document.documentElement;
  const key = 'titanic-atlas-theme';
  let saved; try { saved = localStorage.getItem(key); } catch (_) {}
  const media = matchMedia('(prefers-color-scheme: dark)');
  let explicit = saved === 'light' || saved === 'dark';
  function apply(theme) {
    root.dataset.theme = theme;
    const button = document.getElementById('theme-toggle');
    if (button) {
      const dark = theme === 'dark';
      button.setAttribute('aria-checked', String(dark));
      button.querySelector('.theme-icon').textContent = dark ? '☀' : '☾';
      button.querySelector('.theme-label').textContent = dark ? 'Light mode' : 'Dark mode';
    }
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = theme === 'dark' ? '#081927' : '#f4f8fa';
    document.dispatchEvent(new CustomEvent('atlas-theme-change', {detail: theme}));
  }
  apply(explicit ? saved : (media.matches ? 'dark' : 'light'));
  document.addEventListener('DOMContentLoaded', () => {
    apply(root.dataset.theme);
    document.getElementById('theme-toggle').addEventListener('click', () => {
      const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      explicit = true;
      try { localStorage.setItem(key, next); } catch (_) {}
      apply(next);
    });
  });
  media.addEventListener('change', e => { if (!explicit) apply(e.matches ? 'dark' : 'light'); });
})();
