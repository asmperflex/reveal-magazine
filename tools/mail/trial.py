"""One trial letter in the plain, hand-written form, to the reader whose browser token starts with $READER. Prints no address and no link."""
import html, json, os, smtplib, subprocess, urllib.request
from email.message import EmailMessage
from email.utils import formatdate, make_msgid

reader, slug, home = os.environ['READER'], 'magico-m9', 'https://revealacoustic.com'
assert len(reader) == 12 and all(c in '0123456789abcdef' for c in reader)
sql = f"SELECT r.email, r.mail_token, s.id FROM readers r JOIN sends s ON s.reader_id = r.id WHERE r.device_token LIKE '{reader}%' AND s.slug = '{slug}' ORDER BY s.at DESC LIMIT 1"
out = subprocess.run(['npx', '--yes', 'wrangler@4', 'd1', 'execute', 'reveal-readers', '--remote', '--json', '--command', sql], capture_output=True, text=True)
rows = json.loads(out.stdout)[0]['results'] if out.returncode == 0 else []
if len(rows) != 1: raise SystemExit(f'reader not found (wrangler exit {out.returncode})')
row = rows[0]
pdf, yes, manage = f"{home}/pdf/{slug}.pdf?k={row['id']}", f"{home}/letters/?confirm#{row['mail_token']}", f"{home}/letters/#{row['mail_token']}"
with urllib.request.urlopen(urllib.request.Request(pdf, headers={'User-Agent': 'Mozilla/5.0'})) as r: body = r.read()
assert body.startswith(b'%PDF-')

# Each paragraph is a list of plain strings and (words, address) links.
letter = [
    ['Dear reader,'],
    ['Thank you for spending part of your day with Reveal. The piece you asked for, on the Magico M9, is attached as a PDF, set for reading away from the screen. Should the attachment not open, ', ('the same copy is here', pdf), ' for the next 30 days.'],
    ['If there is a component you would like us to consider next, simply reply to this letter.'],
    ['Should you find this letter under another tab, moving it to Primary will keep the next one within reach.'],
    ['With kind regards,\nReveal Magazine Team'],
    ['Would you like to hear from us now and then? ', ('Yes, please', yes), '. Or ', ('unsubscribe or erase my address', manage), '.'],
]
text = '\n\n'.join(''.join(x if isinstance(x, str) else f'{x[0]} ({x[1]})' for x in p) for p in letter) + '\n'
page = ''.join('<p>' + ''.join(html.escape(x).replace('\n', '<br>') if isinstance(x, str) else f'<a href="{html.escape(x[1])}">{x[0]}</a>' for x in p) + '</p>\n' for p in letter)

m = EmailMessage()
m['From'], m['To'], m['Reply-To'] = 'Reveal Magazine <editor@revealacoustic.com>', row['email'], 'editor@revealacoustic.com'
m['Subject'], m['Date'], m['Message-ID'] = 'The Magico M9 piece you asked for', formatdate(), make_msgid(domain='revealacoustic.com')
m.set_content(text); m.add_alternative(page, subtype='html')
m.add_attachment(body, maintype='application', subtype='pdf', filename='Reveal - Magico M9.pdf')
with smtplib.SMTP_SSL('smtp.resend.com', 465, timeout=30) as s:
    s.login('resend', os.environ['RESEND_API_KEY'].strip()); refused = s.send_message(m)
print('sent' if not refused else 'refused', len(body), 'bytes of PDF')
