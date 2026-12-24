// Reveal's letters: a greeting, the matter, a closing, and a way out. pdfLetter carries a PDF copy, joinLetter confirms the Reveal letter.
// HTML for mail clients (tables, inline styles) and plain text.
export interface Piece { slug: string; title: string; dek: string; kind: string; category: string; minutes: number; path: string }
export interface Mail { subject: string; html: string; text: string }
interface Common { origin: string; token: string; replies: boolean; postal?: string }

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const SERIF = "'Bodoni Moda',Didot,'Bodoni 72',Georgia,'Times New Roman',serif", SANS = "Manrope,'Helvetica Neue',Helvetica,Arial,sans-serif";

const button = (href: string, label: string, dark: boolean) => `<a href="${esc(href)}" style="display:inline-block;padding:14px 24px;margin:0 8px 10px 0;font:700 14px/20px ${SANS};text-decoration:none;border:1px solid #121214;${dark ? 'background:#121214;color:#f2efe9' : 'color:#121214'}">${label}</a>`;
const p = (html: string) => `<p style="margin:0 0 18px;font:400 16px/26px ${SANS};color:#2b2926">${html}</p>`;
const manageUrl = (c: Common) => `${c.origin}/letters/#${c.token}`, confirmUrl = (c: Common) => `${c.origin}/letters/?confirm#${c.token}`;
const reply = (c: Common) => (c.replies ? ' If there is a component you would like us to consider next, simply reply to this letter.' : '');

const ASK = 'You also asked for news and occasional offers from Reveal and its partners. Please confirm, or simply ignore this line and none will come.';
// For a reader who has not been asked: one line, and nothing happens unless they follow it. Kept as the record of consent (functions/api/letters.ts).
export const OFFER = 'Would you like news and occasional offers from Reveal and its partners as well?';
const newsLine = (c: Common, ask: string, label: string) => `<tr><td class="pad" style="padding:0 44px 18px"><p style="margin:0;font:400 14px/22px ${SANS};color:#5a564f">${ask} <a href="${esc(confirmUrl(c))}" style="font-weight:700;color:#94544c">${label}</a></p></td></tr>`;

// The frame every letter shares: masthead, greeting, closing, footer.
function frame(c: Common, m: { subject: string; preview: string; opening: string; middle: string; closing: string; why: string; text: string }): Mail {
  const { origin, postal } = c, { subject, preview, why } = m, host = origin.replace(/^https?:\/\//, ''), manage = manageUrl(c);
  const html = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>${esc(subject)}</title>
<style>@media(max-width:520px){.pad{padding-left:22px!important;padding-right:22px!important}.cv{display:block!important;width:100%!important;padding:22px 0 0!important}.cv img{width:150px!important}.tx{display:block!important;width:100%!important}}</style></head>
<body style="margin:0;padding:0;background:#ddd8cf">
<div style="display:none;max-height:0;overflow:hidden">${esc(preview)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ddd8cf"><tr><td align="center" style="padding:28px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#f7f4ef">
<tr><td class="pad" align="center" bgcolor="#121315" style="padding:34px 44px 30px"><a href="${origin}/" style="font:600 34px/36px ${SERIF};letter-spacing:6px;color:#efece6;text-decoration:none">REVEAL</a><div style="font:400 12px/18px ${SANS};color:#b9b4aa;padding-top:8px">Journal of Acoustic &amp; Reference Audio</div></td></tr>
<tr><td class="pad" style="padding:40px 44px 8px">
${p('Dear reader,')}
${p(m.opening)}
</td></tr>
${m.middle}
<tr><td class="pad" style="padding:4px 44px 40px">
${p(m.closing)}
<p style="margin:0;font:400 16px/26px ${SANS};color:#2b2926">With kind regards,</p>
<p style="margin:6px 0 0;font:italic 400 24px/30px ${SERIF};color:#121214">Reveal Magazine Team</p>
</td></tr>
<tr><td class="pad" style="padding:22px 44px 30px;border-top:1px solid #cfc9bf"><p style="margin:0 0 10px;font:400 12px/19px ${SANS};color:#5a564f">You are receiving this letter because this address was entered on ${host} ${why}</p>
<p style="margin:0 0 10px;font:400 12px/19px ${SANS};color:#5a564f"><a href="${esc(manage)}" style="color:#5a564f">Unsubscribe or erase my address</a> &nbsp;|&nbsp; <a href="${origin}/privacy/" style="color:#5a564f">Privacy</a> &nbsp;|&nbsp; <a href="${origin}/legal/" style="color:#5a564f">Legal notice</a></p>
<p style="margin:0;font:400 12px/19px ${SANS};color:#5a564f">For reference only. All prices are reference prices. Reveal Magazine Team${postal ? `, ${esc(postal)}` : ''}</p></td></tr>
</table></td></tr></table></body></html>`;
  const text = `REVEAL
Journal of Acoustic & Reference Audio

Dear reader,

${m.text}

${m.closing}

With kind regards,
Reveal Magazine Team

--
You are receiving this letter because this address was entered on ${host} ${why}
Unsubscribe or erase my address: ${manage}
Privacy: ${origin}/privacy/
For reference only. All prices are reference prices. Reveal Magazine Team${postal ? `, ${postal}` : ''}
`;
  return { subject, html, text };
}

export function pdfLetter(c: Common & { piece: Piece; pdf: string; letters: string }): Mail {
  const { piece, pdf, origin } = c, online = origin + piece.path;
  const news = c.letters === 'pending' ? [ASK, 'Confirm'] : c.letters === 'none' ? [OFFER, 'Yes, please'] : null;
  const opening = (t: string) => `Thank you for spending part of your day with Reveal. As you asked, your PDF copy of ${t} is attached to this letter, set for reading away from the screen.`;
  return frame(c, {
    subject: `Your PDF copy: ${piece.title}`, preview: `Your PDF copy is attached. ${piece.dek}`,
    opening: opening(`<em>${esc(piece.title)}</em>`),
    middle: `<tr><td class="pad" style="padding:8px 44px 26px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid #121214;border-bottom:1px solid #cfc9bf"><tr>
<td class="cv" width="150" valign="top" style="width:150px;padding:24px 24px 24px 0"><a href="${esc(pdf)}"><img src="${origin}/pdf/${piece.slug}.jpg" width="150" alt="Cover of your PDF copy" style="display:block;width:150px;height:auto;border:0"></a></td>
<td class="tx" valign="top" style="padding:24px 0"><div style="font:700 12px/18px ${SANS};color:#94544c">${esc(piece.kind)}, ${esc(piece.category)}</div>
<div style="font:600 25px/29px ${SERIF};color:#121214;padding:8px 0 10px">${esc(piece.title)}</div>
<div style="font:400 14px/22px ${SANS};color:#5a564f;padding-bottom:18px">${esc(piece.dek)}</div>
${button(pdf, 'Open the PDF', true)}${button(online, 'Read it online', false)}</td></tr></table></td></tr>${news ? newsLine(c, news[0], news[1]) : ''}`,
    closing: `We hope it is good company for a quiet evening and a favourite recording.${reply(c)}`,
    why: 'to request a PDF copy. If that was not you, no action is needed. The download link works for 30 days.',
    text: `${opening(`"${piece.title}"`)}

${piece.title}
${piece.dek}

Open the PDF: ${pdf}
Read it online: ${online}${news ? `

${news[0]}
${news[1]}: ${confirmUrl(c)}` : ''}`,
  });
}

export function joinLetter(c: Common & { page: string }): Mail {
  const opening = 'Thank you for joining us. You asked for news and occasional offers from Reveal and its partners. Please confirm that this mailbox is yours; if you do nothing, none will come.';
  return frame(c, {
    subject: 'Please confirm: news from Reveal', preview: 'One press to confirm.', opening,
    middle: `<tr><td class="pad" style="padding:0 44px 18px">${button(confirmUrl(c), 'Confirm', true)}</td></tr>`,
    closing: `We are glad of your company.${reply(c)}`,
    why: 'to receive news from Reveal. If that was not you, no action is needed.',
    text: `${opening}

Confirm: ${confirmUrl(c)}
Return to your piece: ${c.origin}${c.page}`,
  });
}
