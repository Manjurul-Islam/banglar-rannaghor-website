(() => {
  // Decorative first-visit loader: once per browser session, never a gate (max 1.6s, skipped for reduced motion or deep links).
  const root = document.documentElement;
  let seen = false;
  try { seen = sessionStorage.getItem('br:loaded') === '1'; sessionStorage.setItem('br:loaded', '1'); } catch (e) {}
  if (seen || location.hash || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.addEventListener('DOMContentLoaded', () => document.getElementById('site-loader')?.remove(), { once: true });
    return;
  }
  const start = performance.now();
  root.dataset.loading = '';
  let done = false;
  const hide = () => {
    if (done) return; done = true;
    const el = document.getElementById('site-loader');
    if (el) el.classList.add('is-leaving');
    delete root.dataset.loading;
    setTimeout(() => el && el.remove(), 800);
  };
  setTimeout(hide, 1600);
  addEventListener('load', () => setTimeout(hide, Math.max(0, 1050 - (performance.now() - start))), { once: true });
  addEventListener('pageshow', e => { if (e.persisted) hide(); });
  addEventListener('keydown', hide, { once: true });
  addEventListener('pointerdown', hide, { once: true });
})();
