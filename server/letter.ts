// Reveal's letters: a greeting, the matter, a closing, and a way out. pdfLetter carries a PDF copy, joinLetter confirms the Reveal letter.
// Each in HTML and plain text; joinLetter wears the frame (tables and inline styles, for mail clients).
export interface Piece { slug: string; title: string; dek: string; kind: string; category: string; product?: string; minutes: number; path: string }
export interface Mail { subject: string; html: string; text: string }
interface Common { origin: string; token: string; replies: boolean; postal?: string }

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const SERIF = "'Bodoni Moda',Didot,'Bodoni 72',Georgia,'Times New Roman',serif", SANS = "Manrope,'Helvetica Neue',Helvetica,Arial,sans-serif";

const button = (href: string, label: string) => `<a href="${esc(href)}" style="display:inline-block;padding:14px 24px;margin:0 8px 10px 0;font:700 14px/20px ${SANS};text-decoration:none;border:1px solid #121214;background:#121214;color:#f2efe9">${label}</a>`;
const p = (html: string) => `<p style="margin:0 0 18px;font:400 16px/26px ${SANS};color:#2b2926">${html}</p>`;
const manageUrl = (c: Common) => `${c.origin}/letters/#${c.token}`, confirmUrl = (c: Common) => `${c.origin}/letters/?confirm#${c.token}`;
const reply = (c: Common) => (c.replies ? ' If there is a component you would like us to consider next, simply reply to this letter.' : '');

// What a reader agrees to by pressing Confirm on /letters/, where it is shown. Kept as the record of consent (functions/api/letters.ts).
export const OFFER = 'News and occasional offers from Reveal and its partners, sent to this mailbox.';

// The frame of letters about news: masthead, greeting, closing, footer.
function frame(c: Common, m: { subject: string; preview: string; opening: string; middle: string; closing: string; why: string; text: string }): Mail {
  const { origin, postal } = c, { subject, preview, why } = m, host = origin.replace(/^https?:\/\//, ''), manage = manageUrl(c);
  const html = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>${esc(subject)}</title>
<style>@media(max-width:520px){.pad{padding-left:22px!important;padding-right:22px!important}.cv{display:block!important;width:100%!important;padding:22px 0 0!important}.cv img{width:150px!important}.tx{display:block!important;width:100%!important}}</style></head>
<body style="margin:0;padding:0;background:#ddd8cf">
<div style="display:none;max-height:0;overflow:hidden">${esc(preview)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ddd8cf"><tr><td align="center" style="padding:28px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#f7f4ef">
<tr><td class="pad" align="center" bgcolor="#121315" style="padding:34px 44px 30px"><a href="${origin}/" style="font:600 34px/36px ${SERIF};letter-spacing:6px;color:#efece6;text-decoration:none">REVEAL</a><div style="font:400 12px/18px ${SANS};color:#b9b4aa;padding-top:8px">Acoustic &amp; Reference Journal</div></td></tr>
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
Acoustic & Reference Journal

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

// The PDF copy goes out as a letter written by hand would: a few lines, no masthead, picture or button. Mail services file it with
// personal mail; the framed letter with its offers landed among the promotions (docs/PDF-MAIL.md).
type Words = (string | [label: string, href: string])[];
export function pdfLetter(c: Common & { piece: Piece; pdf: string; letters: string }): Mail {
  const { piece, pdf, postal } = c, name = piece.product?.replace(/^The /, '');
  const leave: Words = [['unsubscribe or erase my address', manageUrl(c)], '.'];
  const letter: Words[] = [
    ['Dear reader,'],
    [`Thank you for spending part of your day with Reveal. The piece you asked for, ${name ? `on the ${name}` : `“${piece.title}”`}, is attached as a PDF, set for reading away from the screen. Should the attachment not open, `, ['the same copy is here', pdf], ' for the next 30 days.'],
    ...(c.replies ? [['If there is a component you would like us to consider next, simply reply to this letter.']] : []),
    ['Should you find this letter under another tab, moving it to Primary will keep the next one within reach.'],
    [`With kind regards,\nReveal Magazine Team${postal ? `\n${postal}` : ''}`],
    c.letters === 'none' ? ['Would you like to hear from us now and then? ', ['Yes, please', confirmUrl(c)], '. Or ', ...leave]
      : c.letters === 'pending' ? ['You also asked to hear from us now and then. ', ['Please confirm', confirmUrl(c)], ', or simply ignore this line and nothing will come. Or ', ...leave]
      : ['Should you ever wish it: ', ...leave],
  ];
  return {
    subject: name ? `The ${name} piece you asked for` : `The piece you asked for: ${piece.title}`,
    html: letter.map((w) => `<p>${w.map((x) => (typeof x === 'string' ? esc(x).replace(/\n/g, '<br>') : `<a href="${esc(x[1])}">${esc(x[0])}</a>`)).join('')}</p>`).join('\n'),
    text: `${letter.map((w) => w.map((x) => (typeof x === 'string' ? x : `${x[0]} (${x[1]})`)).join('')).join('\n\n')}\n`,
  };
}

export function joinLetter(c: Common & { page: string }): Mail {
  const opening = 'Thank you for joining us. You asked for news and occasional offers from Reveal and its partners. Please confirm that this mailbox is yours; if you do nothing, none will come.';
  return frame(c, {
    subject: 'Please confirm: news from Reveal', preview: 'One press to confirm.', opening,
    middle: `<tr><td class="pad" style="padding:0 44px 18px">${button(confirmUrl(c), 'Confirm')}</td></tr>`,
    closing: `We are glad of your company.${reply(c)}`,
    why: 'to receive news from Reveal. If that was not you, no action is needed.',
    text: `${opening}

Confirm: ${confirmUrl(c)}
Return to your piece: ${c.origin}${c.page}`,
  });
}
