/* Preview accounts.
   When the site runs without its Python account server (static hosting such as Vercel), the account API
   is answered here, inside the visitor's own browser: accounts, sessions, saved recipes and plan
   reservations live in this browser's localStorage and are never sent anywhere. Passwords are stored
   only as PBKDF2-SHA256 verifiers. With server.py running, every request goes to the real server. */
(() => {
  'use strict';
  const realFetch = window.fetch.bind(window);
  const subtle = window.crypto && crypto.subtle;
  if (!subtle) return; // insecure context: leave the site's "accounts unavailable" fallback in charge
  const MODE_KEY = 'br:api-mode', USERS = 'br:preview:users', SESSION = 'br:preview:session';
  const TTL = 7 * 86400 * 1000, ITER = 210000;
  const PLANS = ['bondhu', 'poribar'];
  let mode = null;
  try { mode = sessionStorage.getItem(MODE_KEY); } catch (e) {}

  const enc = new TextEncoder();
  const b64 = buf => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const unb64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const random = n => crypto.getRandomValues(new Uint8Array(n));
  async function derive(password, salt) {
    const key = await subtle.importKey('raw', enc.encode(password), 'PBKDF2', false, ['deriveBits']);
    return b64(await subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: ITER }, key, 256));
  }
  const digest = async text => b64(await subtle.digest('SHA-256', enc.encode(text)));
  const same = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };

  const read = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } };
  const write = (k, v) => localStorage.setItem(k, JSON.stringify(v));
  const users = () => read(USERS, {});
  const publicUser = u => u ? { id: u.id, name: u.name, email: u.email } : null;
  function current() {
    const s = read(SESSION, null);
    if (!s || s.expires < Date.now()) { localStorage.removeItem(SESSION); return null; }
    return Object.values(users()).find(u => u.id === s.uid) || null;
  }
  const startSession = u => write(SESSION, { uid: u.id, expires: Date.now() + TTL });
  const save = u => { const all = users(); all[u.email] = u; write(USERS, all); };

  class Problem extends Error { constructor(status, message) { super(message); this.status = status; } }
  function emailKey(text) {
    const key = String(text || '').trim().toLowerCase();
    if (key.length > 254 || !/^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+$/.test(key)) throw new Problem(400, 'Enter a valid email address.');
    return key;
  }
  function passwordOk(p) { if (typeof p !== 'string' || p.length < 10 || p.length > 128) throw new Problem(400, 'Use a password of 10 to 128 characters.'); }

  async function handle(route, method, d) {
    const read = method === 'GET';
    let user = current();
    if (route === 'session') return [200, { user: publicUser(user) }];
    if (route === 'contact') throw new Problem(503, 'Messages need the site’s own server, which isn’t connected to this preview.');
    if (route === 'logout') { localStorage.removeItem(SESSION); return [200, { user: null }]; }
    if (['saved', 'password', 'membership'].includes(route) && !user) throw new Problem(401, 'Log in first.');
    if (route === 'membership') {
      if (!read) {
        if (d.plan === 'none') delete user.membership;
        else if (PLANS.includes(d.plan)) user.membership = { plan: d.plan, status: 'reserved', created: Math.floor(Date.now() / 1000) };
        else throw new Problem(400, 'Unknown plan.');
        save(user);
      }
      return [200, { membership: user.membership || null }];
    }
    if (route === 'saved') {
      if (!read) {
        const ids = window.BR_RECIPES ? new Set(window.BR_RECIPES.map(r => r.id)) : null;
        if (typeof d.id !== 'string' || (ids && !ids.has(d.id))) throw new Problem(400, 'Unknown recipe.');
        const set = new Set(user.saved || []);
        d.saved ? set.add(d.id) : set.delete(d.id);
        user.saved = [...set].sort(); save(user);
      }
      return [200, { ids: user.saved || [] }];
    }
    let code = null;
    if ('email' in d) user = users()[emailKey(d.email)] || null;
    if (route === 'signup') {
      const name = String(d.name || '').trim();
      if (name.length < 1 || name.length > 80) throw new Problem(400, 'Enter a name of 1 to 80 characters.');
      passwordOk(d.password);
      if (user) throw new Problem(409, 'Unable to create an account with this email.');
      const salt = random(16); code = b64(random(18));
      user = { id: Object.keys(users()).length + 1 + Math.floor(Math.random() * 1e6), name, email: emailKey(d.email), salt: b64(salt), verifier: await derive(d.password, salt), recovery: await digest(code), saved: [], created: Date.now() };
      save(user);
    } else if (route === 'login' || route === 'password') {
      const supplied = route === 'login' ? d.password : d.currentPassword;
      const candidate = await derive(String(supplied || ''), user ? unb64(user.salt) : new Uint8Array(16));
      if (!user || !same(candidate, user.verifier)) throw new Problem(401, route === 'login' ? 'Incorrect email or password.' : 'Incorrect current password.');
    } else if (route === 'recover') {
      const candidate = await digest(String(d.code || '').trim());
      if (!user || !same(candidate, user.recovery)) throw new Problem(401, 'Incorrect email or recovery code.');
    } else throw new Problem(404, 'Unknown endpoint.');
    if (route === 'password' || route === 'recover') {
      passwordOk(d.newPassword);
      const salt = random(16);
      user.salt = b64(salt); user.verifier = await derive(d.newPassword, salt);
      if (route === 'recover') { code = b64(random(18)); user.recovery = await digest(code); save(user); localStorage.removeItem(SESSION); return [200, { recoveryCode: code }]; }
      save(user);
    }
    startSession(user);
    const result = { user: publicUser(user) };
    if (code) result.recoveryCode = code;
    return [route === 'signup' ? 201 : 200, result];
  }

  const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });
  async function local(path, opts) {
    const route = path.replace(/^\/api\//, '').replace(/\/$/, '');
    let d = {};
    try { if (opts && opts.body) d = JSON.parse(opts.body); } catch (e) { return json(400, { error: 'Send a valid JSON object.' }); }
    try { const [s, b] = await handle(route, (opts && opts.method) || 'GET', d); return json(s, b); }
    catch (e) { return json(e.status || 500, { error: e.message }); }
  }
  function goLocal() {
    mode = 'local';
    try { sessionStorage.setItem(MODE_KEY, 'local'); } catch (e) {}
    document.documentElement.dataset.api = 'preview';
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', decorate, { once: true }); else decorate();
  }
  window.fetch = async (input, opts) => {
    const url = new URL(typeof input === 'string' ? input : input.url, location.href);
    if (url.origin !== location.origin || !url.pathname.startsWith('/api/')) return realFetch(input, opts);
    if (mode === 'local') return local(url.pathname, opts);
    const res = await realFetch(input, opts);
    if (res.status === 404 || !(res.headers.get('content-type') || '').includes('application/json')) { goLocal(); return local(url.pathname, opts); }
    if (mode !== 'server') { mode = 'server'; try { sessionStorage.setItem(MODE_KEY, 'server'); } catch (e) {} }
    return res;
  };
  if (mode === 'local') goLocal();

  // An honest label wherever accounts appear, plus a contact form that says it can't send.
  function decorate() {
    if (document.querySelector('.api-preview')) return;
    const L = (en, bn) => `<span class="l-en">${en}</span><span class="l-bn" lang="bn">${bn}</span>`;
    const note = `<p class="api-preview" role="note"><svg class="icon" aria-hidden="true"><use href="#i-key"></use></svg><span>${L('<strong>Preview account.</strong> It lives only in this browser so you can try sign up, log in and your kitchen page. Nothing is sent to Banglar Rannaghor.', '<strong>প্রিভিউ অ্যাকাউন্ট।</strong> এটি শুধু এই ব্রাউজারে থাকে, যাতে সাইন আপ, লগ ইন আর আপনার রান্নাঘর পাতা চেষ্টা করে দেখতে পারেন। বাংলার রান্নাঘরে কিছুই পাঠানো হয় না।')}</span></p>`;
    document.querySelectorAll('.auth-card [data-account-form]').forEach(el => el.insertAdjacentHTML('beforebegin', note));
    document.querySelectorAll('[data-account-dashboard] > .wrap').forEach(el => el.insertAdjacentHTML('afterbegin', note));
    document.querySelectorAll('[data-contact-form]').forEach(f => {
      f.insertAdjacentHTML('afterbegin', `<p class="api-off" role="status">${L('Messages need the site’s own server, which isn’t connected to this preview. Write to us on <a href="https://www.instagram.com/banglarrannaghor/" rel="noopener">Instagram</a> for now.', 'বার্তা পাঠাতে সাইটের নিজস্ব সার্ভার লাগে, যা এই প্রিভিউতে যুক্ত নেই। আপাতত <a href="https://www.instagram.com/banglarrannaghor/" rel="noopener">ইনস্টাগ্রামে</a> লিখুন।')}</p>`);
      f.querySelectorAll('button[type=submit]').forEach(b => { b.disabled = true; });
    });
  }
})();
