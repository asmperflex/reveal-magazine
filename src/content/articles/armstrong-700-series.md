---
title: "Armstrong Sold Two Hundred, and One of Its Designers Is Surprised Any Still Work"
seoTitle: "Armstrong 700 Series review: owners' reports"
brand: "armstrong"
kind: "review"
layout: "split"
ending: "balance"
next: "cards"
tier: "high"
category: "amplification"
product: "Armstrong 700 Series"
dek: "A clever British amplifier of which two hundred were sold, and few were expected to last."
summary: "Told that an Armstrong 700 Series was still in working order, one of the people who designed it is said to have reacted with surprise. It is an awkward thing for a designer to be surprised by."
date: "2026-04-29"
updated: "2026-12-23"
readMinutes: 8
type: "Integrated Amplifier"
pros: ["Fast, wide-bandwidth design", "Sister models can sound superb once repaired"]
cons: ["Ran hot and could fail", "Awkward with difficult loudspeakers"]
pull: "Armstrong was asking to be judged on a circuit, and circuits are difficult to judge across a shop counter."
sources: [{"label": "diyAudio: 90 90 volt rails", "url": "https://www.diyaudio.com/community/threads/90-90-volt-rails.139920/page-2"}, {"label": "archive.org: manualsbase id 616547", "url": "https://archive.org/stream/manualsbase-id-616547/616547_djvu.txt"}, {"label": "armstrongkorea.com", "url": "https://www.armstrongkorea.com/sites/default/files/resources/documents/527-H.pdf"}]
image: {"src": "../../assets/photos/fade-armstrong-700-series-1.webp", "alt": "The case opened: a green circuit board with red capacitors, a row of power transistors on their heatsink and, at right, the orange toroidal transformer.", "fit": "cover", "tone": "graphite", "credit": "ukhhsoc.torrens.org"}
thumb: {"src": "../../assets/photos/fade-armstrong-700-series-1.webp", "alt": "The case opened: a green circuit board with red capacitors, a row of power transistors on their heatsink and, at right, the orange toroidal transformer.", "fit": "cover", "tone": "graphite"}
pen: "The Column"
---

Told that an Armstrong 700 Series was still in working order, one of the people who designed it is said to have reacted with surprise.

It is an awkward thing for a designer to be surprised by. Only about 200 were sold, according to the enthusiasts who have pieced the story together, and what is known of the amplifier now lives largely in a forum discussion: a schematic read closely by people who understand such things, a few recollections, and the efforts of one member who contacted Mike Solomon, one of the original designers, for the circuit diagrams and printed-circuit board designs. That an owner of a British amplifier should have to go looking for its author says a good deal about how completely the product, and the business behind it, slipped from view.

## A Budget Name at Quad Prices

Armstrong's name had been attached to budget hi-fi. The 700 Series, a solid-state integrated amplifier from the 1970s or 1980s, was described as the firm's break from that trade and its entry into precision equipment at a high price.

The ambition is easy to understand. A manufacturer of affordable goods tends to live on volume and thin margins, while the prestige, along with the more comfortable profit, sits further up the dealer's shelf. But a company that may decide what it wishes to charge cannot decide what its name is worth to the person paying.

That person had alternatives. For similar money he could have Quad or Linn, and by all accounts he preferred them. Armstrong was asking to be judged on a circuit, and circuits are difficult to judge across a shop counter. The badge is rather easier.

As forum members tell it, some 200 units found owners and the company went bust, its customers unwilling to pay that much for an Armstrong. It is a tidy explanation, perhaps tidier than the death of any firm usually is. Still, it is the one that has come down to us, and it leaves a better question behind. What was Armstrong offering for the money?

The answer lies largely in what the designers chose to leave out.

## What the Schematic Leaves Out

Those who have studied the circuit describe a transformerless design with bipolar output transistors. "Transformerless" is best understood as referring to the signal path, since a large toroidal transformer is plainly visible inside the case, presumably serving the mains supply.

At the front is a push-pull long-tailed pair. The long-tailed pair is the familiar differential input stage, which compares the incoming signal with a sample of the output returned as negative feedback. The push-pull arrangement uses complementary halves, so that the voltage amplifier stage behind it can be driven from both sides. That second stage develops the large signal swing the output transistors require, and one schematic reader likened it to the topology associated with Tom Holman. The comparison was qualified: Holman's arrangement, it was said, with a long-tailed front end added and the cascode missing.

A cascode places a second transistor above the amplifying device, holding the voltage across the latter more nearly constant and so reducing the influence of its internal capacitance. It is a common refinement where rails are high and bandwidth matters. The Apt-1 amplifier, raised separately in the same discussion, was described as having one, together with a Baker clamp, a diode arrangement that keeps a transistor out of deep saturation so that it recovers promptly after being driven to its limit. Armstrong, on this reading, took the plainer course.

The more striking omission concerns compensation. Every feedback amplifier accumulates phase shift as frequency rises. If enough gain remains when the phase has turned far enough, negative feedback becomes positive and the circuit oscillates. The usual remedy is a small capacitor, or several, placed to reduce the gain in a controlled fashion before that point is reached. The Armstrong schematic is reported to show none, and no separate bandwidth limiting either. Stability appears to rest on a single resistor-capacitor network across the input pair.

<!-- cut -->

That network deserves some respect. Placed there, a series resistor and capacitor can reduce the stage's effective gain at high frequencies, which is itself a form of compensation, applied at the input and not around the voltage stage. The attraction is that the voltage stage is spared the work of charging a capacitor whenever the signal moves quickly. Forum members accordingly describe a design with higher open-loop gain, wider bandwidth and faster operation than convention would have produced. Read "faster" as a statement of intent, drawn from a diagram.

The cost is margin. An amplifier stabilised so sparingly depends more heavily on its layout, on the particular transistors fitted and on whatever is connected to its terminals. A replacement device with different characteristics, or a loudspeaker cable of unusual capacitance, is the sort of thing that conventional compensation is there to forgive. The schematic's readers saw the danger, and raised the prospect of oscillation and instability.

Protection was the next thing to go. A VI limiter watches the voltage across the output transistors and the current through them, and steals drive when the combination strays toward what the devices cannot survive. Poorly judged, such a circuit can intervene during ordinary music into an awkward loudspeaker, and do so audibly. Armstrong's position, as one forum member relayed it, was that protection circuits harmed the sound. The 700 Series was therefore built without them.

It is a coherent philosophy. Anything whose job was to restrain the amplifier was regarded with suspicion and, as far as possible, removed. The arrangement asks a good deal of the owner, who becomes, in effect, the protection circuit.

## Ninety Volts Either Side

The supply rails are reported at approximately plus and minus 90 volts, and the output is remembered as around 200 watts. The load at which that rating applied is not stated, and anyone with 4-ohm loudspeakers should treat the omission as a warning.

Some arithmetic shows why. A sine wave delivering 200 watts into 8 ohms requires about 40 volts rms, or 57 volts at the peak, and a peak current of about 7 amperes. Offer the same voltage to a 4-ohm load and the current doubles to some 14 amperes. The schematic readers count two pairs of output transistors, which leaves two devices to share that current on each half of the waveform.

Heat is the sterner matter. Assume that the output stage runs from those 90-volt rails, that they hold firm, and that the stage works in conventional class B or something close to it. The theoretical worst-case dissipation into a resistive 8-ohm load is then a little over 200 watts, spread among four transistors. Into 4 ohms it is roughly 400 watts.

A real supply sags, and real music is not a continuous test tone; both offer some relief. A real loudspeaker takes some of it back. Being reactive, it can ask a transistor to pass heavy current while a large voltage stands across it, which is the condition bipolar devices like least, and the one a VI limiter exists to police.

![Seen from above: the finned heatsink, the gold-tone output bracket with its Hitachi-marked devices, red and yellow capacitors, the toroidal transformer below, and a wiring loom in red, brown, grey and blue.](../../assets/photos/fade-armstrong-700-series-2.webp)

*Seen from above: the finned heatsink, the gold-tone output bracket with its Hitachi-marked devices, red and yellow capacitors, the toroidal transformer below, and a wiring loom in red, brown, grey and blue. Photo: ukhhsoc.torrens.org.*

The objection from multiple forum members was accordingly blunt. Two pairs, they held, were insufficient for a 200-watt amplifier driving real loads; on such rails the output stage would overheat and fail, especially into low impedances. Theirs is an engineering judgement made from the diagram, and the sums above do nothing to embarrass it.

The high voltage caused trouble at the other end of the circuit too. The input stage is reported to be fed from those same lofty rails through regulation made of zener diodes and resistors. The method is simple and cheap. The resistor drops the surplus voltage and turns it into heat for as long as the amplifier is switched on, while the zener holds what remains. Critics judged that the arrangement ran hot, could short and was a hazard to reliability. It is a curious place to find economy in an expensive amplifier.

High rails and high temperatures were not peculiar to Armstrong. The Phase Linear 700B, with rails of about plus and minus 100 volts, was cited in the discussion as another amplifier that runs very hot. The comparison shows that ambitious voltages had company. It does not show that two output pairs were enough.

None of this obliges a particular unit to fail on a particular evening. An amplifier used at moderate levels into an undemanding loudspeaker may spend its life well inside the limits described above. Should it approach them, however, nothing is reported to stand in the way.

## Slightly Warmer Than British

And how did it sound? The best testimony comes at second hand. One forum member had elderly British acquaintances who remembered the amplifier, and they recalled a 200-watt machine that sounded very good, and slightly warmer than the typical British sound.

"Slightly" is the useful word there. Warmth, as listeners commonly use the term, means a tonal balance leaning toward the upper bass and lower midrange, where a cello keeps its body and a male voice its chest. A slight degree of it, set against a national norm, suggests a difference of accent. These were people comparing the Armstrong with the British amplifiers they knew, and what stayed with them was its tone. Nobody, it seems, thought to mention its speed.

That is mildly ironic, given what the circuit was built to do. It is tempting to draw a line from the diagram to the memory: no compensation capacitor for the voltage stage to charge, no limiter to interrupt a demanding passage, ample voltage in hand above ordinary listening levels. Those choices could plausibly bear on how the amplifier behaved when an orchestra reached full cry. They do not, on their own, predict warmth. Wide bandwidth is no recipe for a fuller tonal balance, and the quality its listeners remembered may have owed little to the omissions its designers cared about most.

A neighbouring model offers a little context. An owner of an Armstrong 600 Series amplifier, also solid-state and transformerless, described it as sounding absolutely sublime after a recap. It suggests that the house could build something an owner would cherish, and that age-worn capacitors are worth attending to. The compliment cannot be transferred to the 700, which is a different product with its own risks.

Those risks settle the question of who should leave a survivor alone. The owner of low-impedance loudspeakers is the first. Rails of this height, two output pairs and no reported protection make poor partners for a load that demands twice the current, and on no point were the warnings more pointed.

The second is anyone unwilling to work from the schematic, or to pay a technician who will. A prudent custodian would want the diagram in hand, the hot-running regulators inspected, the ageing capacitors assessed and the output checked for oscillation on an oscilloscope before a favourite pair of loudspeakers was connected. Those who will do all that acquire something rare: an argument about sound, carried through in hardware by a firm that could not persuade enough people to pay for it. Those who find it too much trouble for an integrated amplifier have arrived, somewhat late, at the same decision as the customers who bought the Quad.
