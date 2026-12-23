import { rows, classes } from '../../lib-compare';
export async function GET() {
  const list = await rows();
  return new Response(JSON.stringify({ classes: classes(list), rows: list }), { headers: { 'Content-Type': 'application/json' } });
}
