// The criteria a reader can add in the finder (/prices/). Shared by the page (labels in each row) and its script.
// `pick`: any of the ticked values. `min`: at least the ticked figure. Values come from src/lib-facts.ts.
export interface Criterion { id: string; label: string; kinds: string[] | null; how: 'pick' | 'min'; opts: [string | number, string][]; show?: (v: string) => string }
const AMPS = ['integrated', 'poweramps'], DIGITAL = ['dacs', 'streamers', 'players'];
const same = (...v: string[]): [string, string][] => v.map((x) => [x, x]);
const WAYS: [string, string][] = [['1', '1-way'], ['2', '2-way'], ['2.5', '2½-way'], ['3', '3-way'], ['3.5', '3½-way'], ['4', '4-way'], ['5', '5-way']];
export const CRITERIA: Criterion[] = [
  { id: 'form', label: 'Form', kinds: ['loudspeakers'], how: 'pick', opts: same('Floorstanding', 'Standmount', 'Wall or corner') },
  { id: 'ways', label: 'Crossover', kinds: ['loudspeakers'], how: 'pick', opts: WAYS, show: (v) => WAYS.find(([n]) => n === v)?.[1] ?? `${v}-way` },
  { id: 'sens', label: 'Sensitivity', kinds: ['loudspeakers'], how: 'min', opts: [85, 88, 90, 93, 96, 100].map((n) => [n, `${n} dB and up`]), show: (v) => `${v}\u00a0dB` },
  { id: 'load', label: 'Bass loading', kinds: ['loudspeakers'], how: 'pick', opts: same('Ported', 'Sealed', 'Transmission line', 'Passive radiator') },
  { id: 'design', label: 'Special design', kinds: ['loudspeakers'], how: 'pick', opts: same('Horn', 'Panel or ribbon', 'Open baffle', 'Omnidirectional') },
  { id: 'active', label: 'Built-in amplifiers', kinds: ['loudspeakers'], how: 'pick', opts: same('Active') },
  { id: 'tech', label: 'Technology', kinds: [...AMPS, 'preamps'], how: 'pick', opts: [['Valve', 'Valve (tube)'], ...same('Solid state', 'Hybrid', 'Passive')] },
  { id: 'watts', label: 'Power into 8 ohms', kinds: AMPS, how: 'min', opts: [10, 30, 50, 100, 200, 300, 500].map((n) => [n, `${n} W and up`]), show: (v) => `${(+v).toLocaleString('en-US')}\u00a0W` },
  { id: 'cls', label: 'Class', kinds: AMPS, how: 'pick', opts: same('Class A', 'Class A/AB', 'Class D', 'Class G') },
  { id: 'se', label: 'Output stage', kinds: AMPS, how: 'pick', opts: same('Single-ended') },
  { id: 'dsd', label: 'DSD', kinds: DIGITAL, how: 'min', opts: [[64, 'DSD64 and up'], [128, 'DSD128 and up'], [256, 'DSD256 and up'], [512, 'DSD512 and up']], show: (v) => (v === '0' ? 'No DSD' : `DSD${v}`) },
  { id: 'conv', label: 'Converter', kinds: DIGITAL, how: 'pick', opts: same('Ladder (R2R)', 'Delta-sigma chip', 'Maker’s own') },
  { id: 'tube', label: 'Output stage', kinds: ['dacs', 'players'], how: 'pick', opts: same('Valve output') },
  { id: 'sacd', label: 'Discs', kinds: ['players'], how: 'pick', opts: same('Plays SACD') },
  { id: 'drive', label: 'Drive', kinds: ['turntables'], how: 'pick', opts: same('Belt drive', 'Direct drive', 'Idler drive', 'Thread, tape or rim drive') },
  { id: 'susp', label: 'Suspension', kinds: ['turntables'], how: 'pick', opts: same('Suspended', 'Unsuspended') },
  { id: 'air', label: 'Bearing', kinds: ['turntables'], how: 'pick', opts: same('Air bearing') },
  { id: 'vac', label: 'Record hold', kinds: ['turntables'], how: 'pick', opts: same('Vacuum hold-down') },
  { id: 'gen', label: 'Generator', kinds: ['cartridges'], how: 'pick', opts: same('Moving coil', 'Moving magnet', 'Moving iron', 'Optical') },
  { id: 'from', label: 'Maker’s country', kinds: null, how: 'pick', opts: [] }, // filled by the page
];
export const criterion = (id: string) => CRITERIA.find((c) => c.id === id);
/** The facts of one row, as short words for the line under its name. The country is left to the filter. */
export const said = (f: Record<string, unknown>) => CRITERIA.flatMap((c) => (c.id !== 'from' && f[c.id] !== undefined ? [c.show ? c.show(String(f[c.id])) : String(f[c.id])] : []));
