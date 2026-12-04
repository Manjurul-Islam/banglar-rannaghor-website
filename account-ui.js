(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const all = (s, root = document) => Array.from(root.querySelectorAll(s));
  const isBn = () => document.documentElement.dataset.lang === 'bn';
  const T = (en, bn) => isBn() ? bn : en;
  const L = (en, bn) => `<span class="l-en">${en}</span><span class="l-bn" lang="bn">${bn}</span>`;
  const BN_ERR = window.BR_SERVER_BN || {};
  const tr = m => T(m, BN_ERR[m] || m);
  const page = document.body.dataset.page;
  const authPage = ['login', 'signup', 'recover'].includes(page);
  const dashboard = $('[data-account-dashboard]');
  const fallback = '/account/';
  function safePath(value) {
    if (!value || !value.startsWith('/') || /^\/\/|[\\\u0000-\u001f\u007f]/.test(value)) return fallback;
    try {
      const u = new URL(value, location.origin);
      if (u.origin !== location.origin || /^\/\/|^\/(?:api|login|signup|recover)(?:\/|$)/i.test(u.pathname)) return fallback;
      return u.pathname + u.search + u.hash;
    } catch { return fallback; }
  }
  const query = new URLSearchParams(location.search);
  const target = safePath(authPage ? (query.get('returnTo') || query.get('next')) : location.pathname + location.search + location.hash);
  const authUrl = path => target === fallback ? path : `${path}?returnTo=${encodeURIComponent(target)}`;
  all('[data-auth-switch]').forEach(a => { a.href = authUrl(a.pathname); });
  function nav(user) {
    all('[data-auth-link]').forEach(a => { a.href = user ? fallback : authUrl('/login/'); });
    all('[data-signup-link]').forEach(a => { a.hidden = !!user; a.href = authUrl('/signup/'); });
  }
  nav(null);
  async function request(action, data) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 15000);
    try {
      const options = { credentials: 'same-origin', cache: 'no-store', signal: controller.signal, headers: { Accept: 'application/json' } };
      if (data !== undefined) Object.assign(options, { method: 'POST', body: JSON.stringify(data), headers: { ...options.headers, 'Content-Type': 'application/json' } });
      const response = await fetch(`/api/${action}`, options);
      if (response.status === 404 || !(response.headers.get('content-type') || '').includes('application/json')) { const e = new Error('no-api'); e.status = response.status || 503; e.noApi = true; throw e; }
      const result = await response.json();
      if (!response.ok || result?.error) {
        const error = new Error(typeof result?.error === 'string' ? tr(result.error) : T('The request could not be completed. Please try again.', 'অনুরোধটি সম্পন্ন হয়নি। আবার চেষ্টা করুন।'));
        error.status = response.status;
        throw error;
      }
      return result;
    } catch (error) {
      if (error.status) throw error;
      throw new Error(T('We couldn’t reach the account service. Check your connection and try again.', 'অ্যাকাউন্ট সার্ভিসে পৌঁছানো যায়নি। ইন্টারনেট সংযোগ দেখে আবার চেষ্টা করুন।'));
    } finally { clearTimeout(timer); }
  }
  function reflect(user, error) {
    nav(user);
    if (dashboard || page === 'account') {
      all('[data-profile-name]').forEach(x => { x.textContent = user?.name || ''; });
      all('[data-profile-email]').forEach(x => { x.textContent = user?.email || ''; });
      all('[data-account-private]').forEach(x => { x.hidden = !user; });
      all('[data-account-guest]').forEach(x => { x.hidden = !!user || !!error; });
      const s = $('[data-session-status]'); if (s) s.textContent = error || '';
      const r = $('[data-session-retry]'); if (r) r.hidden = !error;
    }
    window.dispatchEvent(new CustomEvent('br:session', { detail: error ? { user: null, error } : { user } }));
  }
  let revision = 0;
  async function session() {
    const n = ++revision;
    try {
      const data = await request('session');
      if (!data || !Object.hasOwn(data, 'user')) throw new Error(T('Unable to check your session. Please try again.', 'সেশন যাচাই করা যায়নি। আবার চেষ্টা করুন।'));
      if (n === revision) reflect(data.user);
    } catch (error) {
      if (n !== revision) return;
      if (error.noApi) { noApi(); reflect(null); } else reflect(null, error.message);
    }
  }
  // Static hosting (no server.py): say so once, keep guest features working, and don't offer forms that can't submit.
  function noApi() {
    if (window.BR_NO_API) return; window.BR_NO_API = true;
    document.documentElement.dataset.api = 'off';
    const msg = '<p class="api-off" role="status">' + L('Accounts run on the site’s own server, which isn’t connected to this preview. Browsing, saving recipes on this device and cook mode all work.', 'অ্যাকাউন্ট চলে সাইটের নিজস্ব সার্ভারে, যা এই প্রিভিউতে যুক্ত নেই। ব্রাউজ করা, এই ডিভাইসে রেসিপি সেভ আর রান্নার মোড সবই কাজ করবে।') + '</p>';
    all('.auth-card, [data-account-guest], [data-contact-form]').forEach(box => { box.insertAdjacentHTML('afterbegin', msg); });
    all('[data-account-form] fieldset, [data-contact-form] button[type=submit]').forEach(f => { f.disabled = true; });
    all('[data-account-guest]').forEach(x => { x.hidden = false; });
  }
  $('[data-session-retry]')?.addEventListener('click', session);
  window.addEventListener('pageshow', e => { if (e.persisted) session(); });
  session();

  function toggle(button, show) {
    const input = document.getElementById(button.dataset.show);
    input.type = show ? 'text' : 'password';
    button.innerHTML = show ? L('Hide', 'লুকান') : L('Show', 'দেখুন');
    button.setAttribute('aria-pressed', String(show));
  }
  all('[data-show]').forEach(b => b.addEventListener('click', () => toggle(b, document.getElementById(b.dataset.show).type === 'password')));
  const NAMES = { name: ['your name', 'আপনার নাম'], email: ['your email address', 'আপনার ইমেইল ঠিকানা'], password: ['your password', 'আপনার পাসওয়ার্ড'],
    code: ['your recovery code', 'আপনার রিকভারি কোড'], newPassword: ['a new password', 'নতুন পাসওয়ার্ড'], currentPassword: ['your current password', 'বর্তমান পাসওয়ার্ড'] };
  function validate(input) {
    const value = input.value, nm = NAMES[input.name] || ['this field', 'এই ঘর'];
    if (!(input.dataset.secret ? value : value.trim())) return T(`Enter ${nm[0]}.`, `${nm[1]} লিখুন।`);
    if (input.type === 'email' && input.validity.typeMismatch) return T('Enter a valid email address.', 'সঠিক ইমেইল ঠিকানা দিন।');
    if (input.minLength === 10 && (value.length < 10 || value.length > 128)) return T('Use 10 to 128 characters for your password.', 'পাসওয়ার্ডে ১০ থেকে ১২৮ অক্ষর দিন।');
    return '';
  }
  function mark(input, message) {
    const hint = document.getElementById(`${input.id}-error`);
    input.setAttribute('aria-invalid', String(!!message));
    hint.textContent = message;
    hint.hidden = !message;
  }
  function feedback(form, message, ok = false) {
    const box = $('[data-feedback]', form);
    box.setAttribute('role', ok ? 'status' : 'alert');
    box.dataset.ok = String(ok);
    box.textContent = message;
    box.hidden = !message;
    if (message) box.focus();
  }
  function showReceipt(form, code, recovering) {
    const box = $('[data-receipt]');
    form.hidden = true;
    $('.au-switch').hidden = true;
    $('.au-intro').innerHTML = recovering ? L('Your password has been reset.', 'আপনার পাসওয়ার্ড রিসেট হয়েছে।') : L('Your recipe account is ready.', 'আপনার রেসিপি অ্যাকাউন্ট তৈরি।');
    box.hidden = false;
    $('#issued-code').value = code;
    const link = $('[data-continue]');
    link.href = recovering ? authUrl('/login/') : target;
    link.innerHTML = recovering ? L('Continue to log in', 'লগ ইনে যান') : (target === fallback ? L('Continue to my kitchen', 'আমার রান্নাঘরে যান') : L('Continue', 'চালিয়ে যান'));
    $('#recovery-heading').focus();
  }
  $('[data-copy-code]')?.addEventListener('click', async () => {
    const input = $('#issued-code'), status = $('[data-copy-status]');
    try { await navigator.clipboard.writeText(input.value); status.textContent = T('Recovery code copied.', 'রিকভারি কোড কপি হয়েছে।'); }
    catch { input.focus(); input.select(); status.textContent = T('Code selected. Use your device’s copy command.', 'কোড সিলেক্ট করা হয়েছে। ডিভাইসের কপি কমান্ড ব্যবহার করুন।'); }
  });
  window.addEventListener('pagehide', () => {
    if ($('#issued-code')?.value) { $('#issued-code').value = ''; $('[data-receipt]').hidden = true; $('.au-switch').hidden = false; }
    all('[data-account-form]').forEach(f => f.reset());
  });
  const BUSY = { login: ['Logging in…', 'লগ ইন হচ্ছে…'], signup: ['Creating account…', 'অ্যাকাউন্ট তৈরি হচ্ছে…'], password: ['Updating…', 'আপডেট হচ্ছে…'], logout: ['Logging out…', 'লগ আউট হচ্ছে…'], recover: ['Resetting…', 'রিসেট হচ্ছে…'] };
  all('[data-account-form]').forEach(form => {
    const action = form.dataset.accountForm, fields = all('input', form);
    const fieldset = $('fieldset', form), label = $('[type="submit"] [data-label]', form), idle = label.innerHTML;
    fields.forEach(input => {
      if (input.type === 'password') input.dataset.secret = 'true';
      input.addEventListener('input', () => { if (input.getAttribute('aria-invalid') === 'true') mark(input, validate(input)); });
    });
    fieldset.disabled = false;
    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (fieldset.disabled) return;
      feedback(form, '');
      let first;
      fields.forEach(input => {
        if (!input.dataset.secret) input.value = input.value.trim();
        const problem = validate(input); mark(input, problem);
        if (problem && !first) first = input;
      });
      if (first) { first.focus(); return; }
      const data = Object.fromEntries(new FormData(form));
      form.setAttribute('aria-busy', 'true'); fieldset.disabled = true; label.innerHTML = L(...BUSY[action]);
      try {
        const result = await request(action, data);
        form.reset(); all('[data-show]', form).forEach(b => toggle(b, false));
        if (action === 'logout') {
          ++revision; reflect(null); $('[data-account-guest] a')?.focus();
        } else if (action === 'password') {
          feedback(form, T('Your password has been updated.', 'আপনার পাসওয়ার্ড আপডেট হয়েছে।'), true);
        } else if (action === 'recover' || action === 'signup') {
          if (action === 'signup') { ++revision; if (result.user) reflect(result.user); else await session(); }
          else await session();
          if (typeof result.recoveryCode !== 'string' || !result.recoveryCode) throw new Error(T('Your change was saved, but no recovery code was returned. Do not submit again.', 'পরিবর্তন সেভ হয়েছে, কিন্তু রিকভারি কোড আসেনি। আবার জমা দেবেন না।'));
          showReceipt(form, result.recoveryCode, action === 'recover');
        } else {
          ++revision; if (result.user) reflect(result.user); else await session();
          location.assign(target);
        }
      } catch (error) {
        if (error.status === 401 && ['logout', 'password'].includes(action)) await session();
        feedback(form, error.message);
      } finally {
        fieldset.disabled = false; form.removeAttribute('aria-busy'); label.innerHTML = idle;
        const message = $('[data-feedback]', form); if (!message.hidden && !form.closest('[hidden]')) message.focus();
      }
    });
  });
})();
