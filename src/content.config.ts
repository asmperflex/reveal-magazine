import { defineCollection } from 'astro:content';
import { glob, file } from 'astro/loaders';
import { z } from 'astro/zod';

const art = z.enum(['spk', 'spkF', 'spkM', 'amp', 'dac', 'tt', 'hp', 'room', 'cbl', 'spkK', 'spkM9', 'spkW', 'ampD', 'ampC', 'ttX', 'stack']);
const link = z.object({ label: z.string(), url: z.string().url().optional() });

// Each language is its own build: REVEAL_LANG=vi reads the merged Vietnamese content (tools/merge-vi.py).
const VI = process.env.REVEAL_LANG === 'vi';
const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: VI ? './src/content/articles-vi' : './src/content/articles' }),
  schema: ({ image }) => z.object({
    image: z.object({ src: image(), alt: z.string(), fit: z.enum(['cover', 'contain']).default('contain'), tone: z.enum(['studio', 'graphite', 'white']).default('studio'), credit: z.string(), pos: z.string().optional() }).optional(),
    // Home cover: a cut-out (transparent) photograph that floats on the graphite cover band. Only reviews with one rotate on the cover.
    cover: z.object({ src: image(), alt: z.string(), fit: z.enum(['cover', 'contain']).default('contain'), tone: z.enum(['studio', 'graphite', 'white']).default('graphite'), credit: z.string(), pos: z.string().optional() }).optional(),
    thumb: z.object({ src: image(), alt: z.string(), fit: z.enum(['cover', 'contain']).default('cover'), tone: z.enum(['studio', 'graphite', 'white']).default('studio'), pos: z.string().optional() }).optional(),
    title: z.string(),
    seoTitle: z.string().optional(),
    kind: z.enum(['review', 'profile', 'compare', 'essay', 'philosophy', 'segment']),
    category: z.enum(['loudspeakers', 'amplification', 'digital', 'analogue', 'cables', 'rooms', 'headphones']),
    tier: z.enum(['ultra', 'high']).default('high'),
    stage: z.enum(['studio', 'graphite', 'rose']).default('studio'),
    award: z.string().optional(),
    dek: z.string(),
    summary: z.string(),
    art: art.optional(),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    ai: z.boolean().default(false),
    // Daily pieces: the house pen (column) that wrote it and its art direction (rule no. 1: no two pieces look alike).
    pen: z.string().optional(),
    layout: z.enum(['classic', 'noir', 'split', 'essay']).default('classic'),
    houses: z.array(z.string()).optional(),
    tiers: z.array(z.object({ name: z.string(), band: z.string(), examples: z.string(), gains: z.string(), slugs: z.array(z.string()).default([]) })).optional(),
    readMinutes: z.number().default(5),
    sample: z.boolean().default(false),
    featured: z.boolean().default(false),
    // reviews
    brand: z.string().optional(),
    product: z.string().optional(),
    score: z.number().min(0).max(5).optional(),
    scoreLabel: z.string().optional(),
    scoreNote: z.string().optional(),
    price: z.string().optional(),
    priceUsd: z.number().optional(),
    type: z.string().optional(),
    typeNote: z.string().optional(),
    specs: z.array(z.tuple([z.string(), z.string()])).optional(),
    specSource: z.string().optional(),
    consensus: z.array(z.tuple([z.string(), z.number()])).optional(),
    consensusBasis: z.string().optional(),
    pros: z.array(z.string()).optional(),
    cons: z.array(z.string()).optional(),
    pull: z.string().optional(),
    rivals: z.string().optional(),
    // comparisons
    products: z.array(z.object({ image: z.object({ src: image(), alt: z.string(), fit: z.enum(['cover', 'contain']).default('contain'), tone: z.enum(['studio', 'graphite', 'white']).default('studio') }).optional(), brand: z.string().optional(), name: z.string(), short: z.string(), art, price: z.string(), blurb: z.string(), slug: z.string().optional(), pick: z.boolean().default(false) })).optional(),
    character: z.array(z.tuple([z.string(), z.array(z.number())])).optional(),
    specRows: z.array(z.tuple([z.string(), z.array(z.string())])).optional(),
    choose: z.array(z.object({ title: z.string(), text: z.string() })).optional(),
    sources: z.array(link).default([]),
  }),
});

const brands = defineCollection({
  loader: file(VI ? 'src/data/brands-merged-vi.json' : 'src/data/brands.json'),
  schema: z.object({ name: z.string(), origin: z.string(), founded: z.number().optional(), dek: z.string(), tier: z.enum(['ultra', 'high']).default('high'), creed: z.string(), philosophy: z.string(), hallmarks: z.array(z.string()) }),
});

export const collections = { articles, brands };
