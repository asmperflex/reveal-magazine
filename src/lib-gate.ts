const words = (s: string) => s.replace(/<[^>]+>/g, ' ').split(/\s+/).length;
// The rendered text in two: what everyone reads, and what the gate holds back. The writers' own mark first, else after about a third.
export function splitThird(s: string): [string, string] {
  const mark = s.indexOf('<!-- cut -->');
  if (mark > 0) return [s.slice(0, mark), s.slice(mark)];
  const all = words(s);
  for (const m of s.matchAll(/<\/p>\s*(?=<(?:p|h2)[ >])/g)) {
    const head = s.slice(0, m.index! + 4);
    if (words(head) >= all * 0.28 && (head.match(/<blockquote/g) ?? []).length === (head.match(/<\/blockquote/g) ?? []).length) return [head, s.slice(head.length)];
  }
  return [s, ''];
}
