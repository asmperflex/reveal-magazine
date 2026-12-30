type Piece = { data: { brand?: string; products?: { brand?: string }[]; houses?: string[] } };
export const about = (e: Piece, id: string) => e.data.brand === id || !!e.data.products?.some((p) => p.brand === id) || !!e.data.houses?.includes(id);
