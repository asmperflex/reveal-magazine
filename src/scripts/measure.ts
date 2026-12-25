// Counts visits and reading time with Google Analytics. The rules, told to readers on /privacy/ (change both together):
//   - only on the live address, never for a browser that asks not to be tracked (GPC) or is driven by a machine;
//   - in Europe nothing is loaded or stored until the reader says yes; elsewhere it runs unless switched off on /privacy/;
//   - no advertising features, and page addresses travel without their query, bar campaign tags and the search words.
// Opening the site once with ?count=off leaves that device out (Cheetah's own phone and computer); ?count=on takes it back.
const KEY = 'reveal_count';
type Choice = 'yes' | 'no' | null;
export const choice = (): Choice => { try { return localStorage.getItem(KEY) as Choice; } catch { return null; } };
const keep = (v: 'yes' | 'no') => { try { localStorage.setItem(KEY, v); } catch { /* private window: asked again next time */ } };

// The clock's own zone stands for the place: no request, and it errs on the side of asking.
export function mustAsk(zone = Intl.DateTimeFormat().resolvedOptions().timeZone): boolean {
  return !zone || /^(Europe\/|UTC|GMT|Etc\/|(Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe|Faeroe)|Asia\/(Nicosia|Famagusta)|Africa\/Ceuta|America\/(Cayenne|Guadeloupe|Martinique|Marigot|St_Barthelemy)|Indian\/(Reunion|Mayotte)|Arctic\/Longyearbyen)$)/.test(zone);
}

const id = document.documentElement.dataset.count;
const w = window as any;
const barred = () => (navigator as any).globalPrivacyControl === true || navigator.webdriver && !w.__countTest;

function cleanAddress() {
  const from = new URLSearchParams(location.search), to = new URLSearchParams();
  from.forEach((v, k) => { if (k.startsWith('utm_') || (k === 'q' && !v.includes('@'))) to.append(k, v); });
  const q = to.toString();
  return location.origin + location.pathname + (q ? '?' + q : '');
}
let started = false;
function start() {
  if (!id || barred()) return;
  w[`ga-disable-${id}`] = false;
  if (started) return;
  started = true;
  w.dataLayer = w.dataLayer || [];
  w.gtag = function () { w.dataLayer.push(arguments); };
  w.gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
  w.gtag('js', new Date());
  w.gtag('config', id, { page_location: cleanAddress(), allow_google_signals: false, allow_ad_personalization_signals: false, cookie_expires: 395 * 86400 });
  const s = document.createElement('script'); s.async = true; s.src = `https://www.googletagmanager.com/gtag/js?id=${id}`; document.head.append(s);
}
function stop() {
  if (id) w[`ga-disable-${id}`] = true;
  for (const c of document.cookie.split('; ')) {
    const name = c.split('=')[0];
    if (/^_ga(_|$)/.test(name)) for (const d of ['', `; domain=.${location.hostname}`]) document.cookie = `${name}=; path=/; max-age=0${d}`;
  }
}
export const counting = () => !!id && !barred() && (choice() === 'yes' || (choice() === null && !mustAsk()));
export function choose(yes: boolean) { keep(yes ? 'yes' : 'no'); if (yes) start(); else stop(); }

function ask() {
  const box = document.createElement('aside');
  box.className = 'countask'; box.setAttribute('aria-label', 'Counting visits');
  box.innerHTML = '<p>May we count your visit, to learn what is read? <a href="/privacy/#counting">Privacy</a></p><div><button type="button">Yes</button><button type="button">No</button></div>';
  box.querySelectorAll('button').forEach((b, i) => b.addEventListener('click', () => { choose(i === 0); box.remove(); }));
  document.body.append(box);
}
export function begin() {
  const say = new URLSearchParams(location.search).get('count');
  if (say === 'off' || say === 'on') {
    choose(say === 'on');
    history.replaceState(null, '', location.pathname + location.hash);
  }
  if (!id || barred() || (location.hostname !== 'revealacoustic.com' && !w.__countTest)) return;
  if (counting()) start();
  else if (choice() === null) ask();
}
