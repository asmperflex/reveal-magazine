// The comparator: up to three components, always of one kind.
import type { Row } from '../lib-compare';
type Kind = { id: string; name: string; one: string; n: number };
const $ = <E extends HTMLElement>(id: string) => document.getElementById(id) as E;
const MAX = 3;
const PLACE = ['First component', 'Second component', 'Third component'];
const COUNT = ['none', 'one', 'two', 'three'];
const root = $('kx'), slots = $('kSlots'), out = $('kOut'), dlg = $<HTMLDialogElement>('kDlg'), list = $('kList'), find = $<HTMLInputElement>('kFind'), kindBar = $('kKinds');

let rows: Row[] = [], kinds: Kind[] = [];
let chosen: Row[] = [];
let place = 0; // the place the open list will fill
let filter = ''; // the kind shown in the open list; '' is every kind

let loading: Promise<void> | undefined;
const load = () => (loading ??= fetch('/compare/data.json').then((r) => { if (!r.ok) throw new Error(String(r.status)); return r.json(); }).then((d) => { rows = d.rows; kinds = d.classes; }).catch((e) => { loading = undefined; throw e; }));

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const plain = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f’'.\-/]/g, '').toLowerCase();
const full = (r: Row) => (r.b && r.b !== r.n ? `${r.b} ${r.n}` : r.n);
const kindOf = (id: string) => kinds.find((k) => k.id === id)!;
// What the open list must match: the kind of the components in the *other* places.
const lock = () => chosen.find((_, i) => i !== place)?.c;

function table() {
  if (!chosen.length) return '';
  const keys = [...new Set(chosen.flatMap((r) => (r.sp ?? []).map(([k]) => k)))];
  const has = (k: string) => chosen.filter((r) => r.sp?.some(([x]) => x === k)).length;
  // Figures that can be compared stay in view; those stated for one piece only wait behind a button.
  const shared = keys.filter((k) => has(k) > 1 || chosen.length === 1), lone = keys.filter((k) => !shared.includes(k));
  const row = (name: string, f: (r: Row) => string | undefined, cls = '') => (chosen.some((r) => f(r)) ? `<tr role="row" class="${cls}"><th role="rowheader" scope="row">${esc(name)}</th>${chosen.map((r) => `<td role="cell">${f(r) || '<span class="na" aria-label="Not stated">—</span>'}</td>`).join('')}</tr>` : '');
  const figure = (k: string) => row(k, (r) => { const v = r.sp?.find(([x]) => x === k)?.[1]; return v && esc(v); });
  const items = (l?: string[]) => l?.length && `<ul>${l.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>`;
  const top = Math.max(...chosen.map((r) => r.s ?? 0)), alone = chosen.filter((r) => r.s === top).length === 1 && chosen.filter((r) => r.s).length > 1;
  return `<table role="table" class="kt" style="--n:${chosen.length}"><caption class="sr">${esc(chosen.map(full).join(', '))}</caption><thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col"><span class="sr">Quality</span></th>${chosen.map((r) => `<th role="columnheader" scope="col"><small>${esc(r.b)}</small>${esc(r.n)}</th>`).join('')}</tr></thead><tbody role="rowgroup">`
    + row('Ref. price', (r) => r.pr && esc(r.pr), 'pr')
    + row('Tier', (r) => (r.x ? 'Ultra high-end' : 'High-end'))
    + row('Type', (r) => r.t && esc(r.t))
    + row('Consensus rating', (r) => (r.s ? `<span class="${alone && r.s === top ? 'best' : ''}">${r.s} / 5</span>` : ''))
    + shared.map(figure).join('')
    + row('In its favour', (r) => items(r.p) || '')
    + row('To weigh', (r) => items(r.q) || '')
    + row('In full', (r) => `<a class="more" href="${r.u}" aria-label="Read about the ${esc(full(r))}">Read the piece</a>`)
    + '</tbody>' + (lone.length ? `<tbody role="rowgroup" id="kLone" hidden>${lone.map(figure).join('')}</tbody>` : '') + '</table>'
    + (lone.length ? `<button type="button" class="klone" aria-expanded="false" aria-controls="kLone">Show ${lone.length} more ${lone.length > 1 ? 'figures' : 'figure'}, stated for one piece only</button>` : '');
}

function draw() {
  const n = chosen.length, kind = n ? kindOf(chosen[0].c) : undefined;
  root.dataset.n = String(n);
  $('kKick').textContent = n ? 'Comparing' : 'Three places';
  $('kKind').textContent = kind ? kind.name : 'Any kind';
  $('kNote').textContent = !n ? 'Choose the first component.' : n < MAX ? `${COUNT[n][0].toUpperCase() + COUNT[n].slice(1)} of three chosen. The next will be another ${kind!.one}.` : 'Three of three chosen.';
  $('kClear').hidden = !n;
  $('kTrios').hidden = n > 0;
  slots.innerHTML = Array.from({ length: MAX }, (_, i) => {
    const r = chosen[i];
    if (!r) return `<li class="kslot"><button type="button" class="kadd" data-i="${i}"${i > n ? ' disabled' : ''}><i aria-hidden="true"></i><span>${n ? `Add ${/^[aeiou]/i.test(kind!.one) ? 'an' : 'a'} ${esc(kind!.one)}` : PLACE[i]}</span></button></li>`;
    return `<li class="kslot on"><a href="${r.u}" tabindex="-1" aria-hidden="true"><span class="stage ph ${r.f}">${r.i ? `<img src="${r.i}" alt="" decoding="async">` : ''}</span></a><small>${esc(r.b)}</small><b>${esc(r.n)}</b><button type="button" class="kchange" data-i="${i}" aria-label="Change the ${esc(full(r))}">Change</button><button type="button" class="kout" data-out="${i}" aria-label="Remove the ${esc(full(r))}">×</button></li>`;
  }).join('');
  out.innerHTML = table();
  const q = n ? `?with=${chosen.map((r) => r.id).join(',')}` : '';
  if (location.search !== q) history.replaceState(null, '', location.pathname + q + location.hash);
}

function drawList() {
  const words = plain(find.value).split(/\s+/).filter(Boolean);
  const locked = lock();
  const only = locked ?? filter;
  const hit = rows.filter((r) => (!only || r.c === only) && words.every((w) => plain(`${full(r)} ${r.t ?? ''}`).includes(w)));
  const here = chosen[place];
  const item = (r: Row) => {
    const at = chosen.indexOf(r);
    return `<li><button type="button" data-id="${r.id}"${at >= 0 ? ' disabled' : ''}><span><small>${esc(r.b)}</small>${esc(r.n)}</span><em>${at >= 0 ? 'In the comparison' : r.x ? 'Ultra' : ''}</em></button></li>`;
  };
  list.innerHTML = (here ? `<ul><li><button type="button" class="knone" data-none><span>None</span><em>Leave this place empty</em></button></li></ul>` : '')
    + (hit.length ? kinds.filter((k) => hit.some((r) => r.c === k.id)).map((k) => `<section><h3>${esc(k.name)}</h3><ul>${hit.filter((r) => r.c === k.id).map(item).join('')}</ul></section>`).join('') : `<p class="kempty">Nothing by that name${only ? ` among ${esc(kindOf(only).name.replace(/^[A-Z](?=[a-z])/, (c) => c.toLowerCase()))}` : ''}.</p>`);
  list.scrollTop = 0;
}

function drawKinds() {
  const locked = lock();
  $('kLock').hidden = !locked;
  kindBar.hidden = !!locked;
  if (locked) $('kLock').firstElementChild!.textContent = `${kindOf(locked).name} only, to match your choice.`;
  else kindBar.innerHTML = [{ id: '', name: 'Every kind' }, ...kinds].map((k) => `<button type="button" data-k="${k.id}" aria-pressed="${k.id === filter}">${esc(k.name)}</button>`).join('');
  $('kTitle').textContent = chosen[place] ? 'Change component' : locked ? `Add ${/^[aeiou]/i.test(kindOf(locked).one) ? 'an' : 'a'} ${kindOf(locked).one}` : 'Choose a component';
}

async function open(i: number) {
  place = i;
  find.value = '';
  $('kTitle').textContent = 'Choose a component';
  if (!dlg.open) dlg.showModal();
  // On a phone the keyboard would hide the list, so the search field waits to be touched.
  (matchMedia('(pointer: coarse)').matches ? $('kTitle') : find).focus();
  if (!rows.length) { $('kLock').hidden = kindBar.hidden = true; list.innerHTML = '<p class="kempty">Opening the collection…</p>'; }
  try { await load(); } catch { list.innerHTML = '<p class="kempty">The collection did not load. Please close this and try again.</p>'; return; }
  filter = chosen[i]?.c ?? '';
  drawKinds(); drawList();
}
const focusPlace = (i: number) => slots.querySelector<HTMLElement>(`[data-i="${Math.min(i, MAX - 1)}"]:not(:disabled)`)?.focus();
const clear = () => { chosen = []; draw(); };
const put = (i: number, r?: Row) => { if (r) chosen[Math.min(i, chosen.length)] = r; else chosen.splice(i, 1); draw(); };

slots.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLElement>('button');
  if (!b) return;
  if (b.dataset.out) { const i = +b.dataset.out; put(i); focusPlace(Math.min(i, chosen.length)); } else open(+b.dataset.i!);
});
out.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLElement>('.klone');
  if (b) { $('kLone').hidden = false; b.remove(); const h = $('kLone').querySelector<HTMLElement>('th')!; h.tabIndex = -1; h.focus({ preventScroll: true }); }
});
// Once the photographs have scrolled away, the names stay at the top of the table.
new IntersectionObserver(([e]) => out.classList.toggle('named', !e.isIntersecting && e.boundingClientRect.top < 0), { rootMargin: '-110px 0px 0px' }).observe(slots);
$('kClear').addEventListener('click', () => { clear(); focusPlace(0); });
$('kClose').addEventListener('click', () => dlg.close());
$('kOther').addEventListener('click', () => { clear(); open(0); });
dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
dlg.addEventListener('close', () => focusPlace(place));
find.addEventListener('input', drawList);
kindBar.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLElement>('button');
  if (!b) return;
  filter = b.dataset.k!;
  kindBar.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
  drawList();
});
list.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLElement>('button');
  if (!b) return;
  put(place, 'none' in b.dataset ? undefined : rows.find((r) => r.id === b.dataset.id));
  dlg.close();
});
// Arrow keys walk the list; Enter in the search field takes the first match.
dlg.addEventListener('keydown', (e) => {
  const all = Array.from(list.querySelectorAll<HTMLButtonElement>('button:not(:disabled)')), at = all.indexOf(document.activeElement as HTMLButtonElement);
  if (document.activeElement === find && e.key === 'Enter' && find.value.trim()) { e.preventDefault(); all.find((b) => b.dataset.id)?.click(); }
  if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && (at >= 0 || document.activeElement === find)) { e.preventDefault(); (all[at + (e.key === 'ArrowDown' ? 1 : -1)] ?? (e.key === 'ArrowUp' ? find : all[at]))?.focus(); }
});

// A comparison has its own address, so it can be kept or sent. A link that mixes kinds keeps only the kind of its first component.
async function start(ids: string[]) {
  await load();
  const got = [...new Set(ids)].map((id) => rows.find((r) => r.id === id)).filter((r) => !!r) as Row[];
  chosen = got.filter((r) => r.c === got[0].c).slice(0, MAX);
  draw();
}
$('kTrios').addEventListener('click', (e) => {
  const a = (e.target as HTMLElement).closest<HTMLElement>('a');
  if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
  e.preventDefault();
  start(a.dataset.ids!.split(',')).then(() => { root.scrollIntoView({ block: 'start' }); focusPlace(0); }, () => { location.href = (a as HTMLAnchorElement).href; });
});
const asked = new URLSearchParams(location.search).get('with');
if (asked) start(asked.split(',')).catch(() => {});
else addEventListener('load', () => setTimeout(() => load().catch(() => {}), 1200));
