import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { ogCard } from '../../lib-og';
import { pic } from '../../lib';

export const getStaticPaths = async () => (await getCollection('articles')).filter((e) => e.data.image ?? pic(e.data)).map((e) => ({ params: { slug: e.id }, props: { e } }));
export const GET: APIRoute = async ({ props }) => new Response(await ogCard((props as any).e.data), { headers: { 'Content-Type': 'image/jpeg' } });
