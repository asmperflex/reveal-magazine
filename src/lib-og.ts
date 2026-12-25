// The picture that travels with a link (Facebook, X, chat apps, Google): one 1200 x 630 JPEG per piece, same photograph as on its page.
import { readFile } from 'node:fs/promises';
import sharp from 'sharp';
import { pic } from './lib';

export const OG = { width: 1200, height: 630 };
export const OG_HOUSE = { path: '/og-reveal.jpg', alt: 'Reveal, Acoustic & Reference Journal' };
const GROUND = { studio: '#e9e5de', graphite: '#17181a', white: '#ffffff' } as const;

const photo = (d: any) => d.image ?? pic(d);
export const ogOf = (e: any) => { const p = e && photo(e.data); return p ? { path: `/og/${e.id}.jpg`, alt: p.alt as string } : OG_HOUSE; };

export async function ogCard(d: any): Promise<Uint8Array<ArrayBuffer>> {
  const p = photo(d);
  const { width: W, height: H } = OG;
  const src = sharp(await readFile(p.src.fsPath), { failOn: 'none' }).rotate();
  const { data, info } = await src.resize(1600, 1600, { fit: 'inside', withoutEnlargement: true }).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  const img = () => sharp(data, { raw: { width: info.width, height: info.height, channels: 4 } });
  const px = (x: number, y: number) => { const i = (y * info.width + x) * 4; return [data[i], data[i + 1], data[i + 2], data[i + 3]]; };
  const edge: number[][] = [];
  for (let k = 0; k <= 40; k++) {
    const x = Math.round((k / 40) * (info.width - 1)), y = Math.round((k / 40) * (info.height - 1));
    edge.push(px(x, 0), px(x, info.height - 1), px(0, y), px(info.width - 1, y));
  }
  const clear = edge.some((c) => c[3] < 128);
  const mid = [0, 1, 2].map((i) => edge.map((c) => c[i]).sort((a, b) => a - b)[edge.length >> 1]);
  const plain = !clear && edge.every((c) => mid.every((m, i) => Math.abs(c[i] - m) < 14));
  const jpg = async (s: sharp.Sharp) => new Uint8Array(await s.jpeg({ quality: 82, mozjpeg: true }).toBuffer());
  // A cut-out floats on the page's own ground; a photograph on a plain ground carries that ground to the edges.
  if (clear || plain) {
    const background = clear ? GROUND[(p.tone ?? 'studio') as keyof typeof GROUND] : { r: mid[0], g: mid[1], b: mid[2] };
    const pad = clear ? 40 : 0;
    const top = await img().resize(W - pad * 2, H - pad * 2, { fit: 'inside' }).png().toBuffer();
    return jpg(sharp({ create: { width: W, height: H, channels: 3, background } }).composite([{ input: top }]));
  }
  // A room or a detail fills the frame; a tall one stands whole before a soft blur of itself.
  if (info.width / info.height >= 1.2) return jpg(img().resize(W, H, { fit: 'cover' }).flatten({ background: '#e9e5de' }));
  const back = await img().resize(W >> 2, H >> 2, { fit: 'cover' }).blur(14).modulate({ brightness: 0.72 }).toColourspace('srgb').png().toBuffer();
  const full = await sharp(back).resize(W, H).png().toBuffer();
  return jpg(sharp(full).composite([{ input: await img().resize(W, H, { fit: 'inside' }).png().toBuffer() }]).flatten());
}
