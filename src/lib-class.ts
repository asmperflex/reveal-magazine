// Like with like: the comparator only sets a component beside others of its own class.
// A section is too wide for that (Amplification holds preamplifiers and power amplifiers), so the class is read from the article's `type`.
// First match wins. A type that matches nothing is not offered in the comparator.
export const CLASSES = [
  { id: 'headphones', name: '', test: /^(?!.*amplifier).*(headphone|earphone|in-ear)/i, off: true },
  { id: 'loudspeakers', name: 'Loudspeakers', one: 'loudspeaker', test: /^(?!.*(cable|filter|isolation|stand$|driver|drive unit|management|subwoofer))(.*(loudspeaker|speaker|standmount|floorstand|studio monitor|monitor loudspeaker|line-source).*)$/i },
  { id: 'integrated', name: 'Integrated amplifiers', one: 'integrated amplifier', test: /integrated.*(amplifier|$)|receiver/i },
  { id: 'phono', name: 'Phono stages', one: 'phono stage', test: /phono (pre|stage|amp)/i },
  { id: 'headamps', name: 'Headphone amplifiers', one: 'headphone amplifier', test: /headphone amplifier/i },
  { id: 'preamps', name: 'Preamplifiers', one: 'preamplifier', test: /pre-?amp|monitor controller/i },
  { id: 'poweramps', name: 'Power amplifiers', one: 'power amplifier', test: /power amplifier|monoblock|mono .*amplifier|stereo amplifier/i },
  { id: 'processors', name: 'AV processors', one: 'AV processor', test: /av processor/i },
  { id: 'tubes', name: 'Valves', one: 'valve', test: /vacuum tube/i },
  { id: 'digitalcables', name: 'Digital cables', one: 'digital cable', test: /(digital|usb).*cable/i },
  { id: 'speakercables', name: 'Speaker cables', one: 'speaker cable', test: /speaker cable/i },
  { id: 'interconnects', name: 'Interconnects', one: 'interconnect', test: /interconnect/i },
  { id: 'powercords', name: 'Power cords', one: 'power cord', test: /(power|mains) (cord|cable|lead)/i },
  { id: 'power', name: 'Power conditioning', one: 'power conditioner', test: /(power|mains) (conditioner|distributor|filter|regenerator)|isolation transformer/i },
  { id: 'streamers', name: 'Streamers & servers', one: 'streamer or server', test: /streamer|music server/i },
  { id: 'players', name: 'Disc players & transports', one: 'disc player or transport', test: /\b(cd|sacd|blu-ray|disc)\b.*(player|transport)/i },
  { id: 'dacs', name: 'Digital converters', one: 'digital converter', test: /\bdac\b|d\/a|digital-to-analog|digital music system/i },
  { id: 'cartridges', name: 'Cartridges', one: 'cartridge', test: /cartridge/i },
  { id: 'tonearms', name: 'Tonearms', one: 'tonearm', test: /tonearm/i },
  { id: 'turntables', name: 'Turntables', one: 'turntable', test: /turntable/i },
  { id: 'tape', name: 'Tape machines', one: 'tape machine', test: /tape (recorder|deck|machine)|cassette deck/i },
  { id: 'racks', name: 'Equipment racks', one: 'equipment rack', test: /\brack\b/i },
  { id: 'isolation', name: 'Isolation', one: 'isolation support', test: /isolation (feet|cones?|platform)/i },
  { id: 'subwoofers', name: 'Subwoofers', one: 'subwoofer', test: /subwoofer/i },
  { id: 'drivers', name: 'Drive units', one: 'drive unit', test: /driver$|drive unit|tweeter|woofer/i },
  { id: 'microphones', name: 'Microphones', one: 'microphone', test: /microphone/i },
] as { id: string; name: string; one: string; test: RegExp; off?: boolean }[];

export const classOf = (type?: string) => { const c = CLASSES.find((k) => k.test.test(type ?? '')); return c && !c.off ? c.id : undefined; };

// Makers and magazines name the same figure in several ways. One name per figure, so that rows line up.
const SAME: [RegExp, string][] = [
  [/^(response|frequency range|frequency response)$/i, 'Frequency response'],
  [/^(size|dimensions)$/i, 'Dimensions'],
  [/^(tweeters?|treble)$/i, 'Tweeter'],
  [/^woofers?$/i, 'Woofer'],
  [/^crossovers?$/i, 'Crossover'],
  [/^(efficiency|sensitivity)$/i, 'Sensitivity'],
  [/^(cabinet|enclosure|enclosures)$/i, 'Cabinet'],
  [/^(converters?|conversion)$/i, 'Converter'],
  [/^conductors?$/i, 'Conductors'],
  [/^output (tubes|valves)$/i, 'Output valves'],
  [/^(signal-to-noise( ratio)?|signal to noise|a-weighted s\/n)$/i, 'Signal-to-noise ratio'],
  [/^wow (and|&) flutter$/i, 'Wow and flutter'],
  [/^price$/i, 'Ref. price, in detail'],
];
export function specs(rows: [string, string][] = []): [string, string][] {
  const out: [string, string][] = [];
  for (const [k, v] of rows) {
    let key = SAME.find(([r]) => r.test(k))?.[1] ?? k;
    if (/^(output|rated power|continuous power)$/i.test(k) && /\d\s?W\b/.test(v)) key = 'Power';
    // never overwrite a figure the page already gives under that name
    out.push([out.some(([x]) => x === key) ? k : key, v]);
  }
  return out;
}
