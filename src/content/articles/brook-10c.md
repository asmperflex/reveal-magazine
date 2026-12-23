---
title: "Can Two 2A3s Really Make Thirty Watts?"
seoTitle: "Brook 10C review: owners' reports and price"
brand: "brook"
kind: "review"
layout: "split"
ending: "debate"
next: "feature"
tier: "high"
category: "amplification"
product: "Brook 10C"
dek: "A push-pull amplifier from the triode years, a doubtful power claim, and the engineer's own answer."
summary: "The capacitors are toasted. That is the owner's word for them, and he adds that the whole Brook 10C is highly suspect, with cigarette residue left behind by some earlier life."
date: "2026-10-21"
updated: "2026-12-23"
readMinutes: 9
price: "$800 / used pair, one listing"
type: "Power Amplifier"
pros: ["Low-distortion triode output with bias control", "Rewards careful restoration"]
cons: ["Thirty watts arrive in class AB2, not class A", "Old capacitors must be replaced with care"]
pull: "The textbook and the brochure were describing different things."
sources: [{"label": "Audio Engineering, June 1947: Edinger on automatic bias control", "url": "https://www.tubecad.com/2007/12/15/High-Quality%20Audio%20Amplifier%20With%20Automatic%20Bias%20Control.pdf"}, {"label": "Radiomuseum: Brook 10C", "url": "https://www.radiomuseum.org/r/brook_10c.html"}, {"label": "Radiomuseum: Brook 10C3 system", "url": "https://radiomuseum.org/r/brook_10c3.html"}, {"label": "AudioKarma: Brook 10C 2A3 monoblock", "url": "https://audiokarma.org/forums/threads/brook-10c-2a3-monoblock.110177/"}, {"label": "AudioKarma: Brook 10C with 4B preamp", "url": "https://audiokarma.org/forums/threads/brook-10c-4b-preamp.845285/"}, {"label": "diyAudio: Brook 10C clone", "url": "https://www.diyaudio.com/community/threads/brook-10c-clone.182696/"}, {"label": "Audiogon: a pair of 10Cs in Australia", "url": "https://www.audiogon.com/listings/brook-10c-amplifers-pair-excellent-condition-australia"}]
image: {"src": "../../assets/photos/fade-brook-10c-pair.webp", "alt": "A pair of old Brook 10C chassis in bare metal, with large transformers at each end and tubes in rows between them", "fit": "cover", "tone": "graphite", "credit": "a seller in Australia, via Audiogon"}
thumb: {"src": "../../assets/photos/fade-brook-10c-pair.webp", "alt": "A pair of old Brook 10C chassis in bare metal, with large transformers at each end and tubes in rows between them", "fit": "cover", "tone": "graphite"}
pen: "The Ledger"
---

The capacitors are toasted. That is the owner's word for them, and he adds that the whole Brook 10C is highly suspect, with cigarette residue left behind by some earlier life. A variac would let him raise the mains voltage by degrees while watching for trouble. He has not used it. So far the amplifier has yielded only damage, dirt and a sensible reluctance to go further.

Against that, set the number attached to the model. The 10C is a mono amplifier with a push-pull pair of 2A3 triodes at its output, and it is claimed to deliver thirty watts. An amplifier in this state can neither support the figure nor refute it. Another owner of an old tube amplifier, unused for years, said he knew enough not to plug it in and play. The inquiry therefore has to begin away from the wall socket, with the arithmetic, the circuit and the people who have had one of these on the bench.

## The Number in Dispute

The doubt is easy to state. The 2A3 is a directly heated power triode of modest dissipation, and the classic tube-manual conditions for a push-pull pair in class AB1 give about 15 watts with fixed bias and about 10 with cathode bias. Thirty is twice the better figure and three times the other.

One forum member has openly questioned the claim, and the question deserves to stand. A power rating means little without the distortion at which it was taken, the length of time it was held and the mains voltage on the day. That last point matters here: the 10C accepts AC supplies from 105 to 125 volts, a span wide enough to shift any result that depends on the high-tension rail. A buyer should also know that we can find no frequency response or sensitivity figure to set beside the thirty watts.

Still, the dispute is smaller than it sounds. Between 15 and 30 watts lies 3 dB, which is useful when an orchestra reaches full cry but will not turn a difficult loudspeaker into an easy one. Method is the more interesting matter. If the figure is real, something in this circuit is persuading a pair of small triodes to work well beyond their textbook conditions.

Brook told anyone who cared to read it what that something was. In June 1947 J. R. Edinger, of Brook Electronics, described the company's amplifier in the journal Audio Engineering. A pair of 2A3s, or their 6.3-volt relatives the 6B4G, runs in pure class A up to about 5 watts. Above that it slides into class AB2, where the grids are allowed to draw current, and carries on to 30 watts with less than 2.5 per cent distortion.

The textbook and the brochure were describing different things. The 15 watts belongs to a stage whose grids never draw current. The 30 belongs to one whose grids do, and which has been given a driver strong enough to feed them. It is still a maker's figure, printed by a maker's man, but it comes with a method and a distortion reading, which is more than most power claims of any period can say.

<!-- cut -->

## A Bias That Watches

The individually sold 10C carries eleven tubes, and one of them, a 7N7 dual triode, is assigned to bias control. That is an extravagant allocation. A designer content with a cathode resistor, or with a simple negative supply and a potentiometer, has no need to spend an active device on the job. Its presence suggests a bias that is managed, perhaps one that responds to what the amplifier is doing.

One forum member called the arrangement unusual and admitted that he did not fully understand it. Edinger's article does the explaining. The current of both output tubes passes through a small pilot resistor. The voltage across it is amplified by two stages, and the result sets the grid bias. The clever part is what the circuit listens to: the lowest point the current reaches, and not its average, with a long time constant to steady it. A loud passage raises the average current, and a simpler automatic bias would take that for trouble and choke the stage just when it was needed. This one holds still.

The rest of the signal path is better described. A 7A4 triode sits ahead of the output stage in this version. According to forum accounts, the 10C is direct-coupled from a cathode follower and uses a driver coupling transformer shunted by a capacitor. Each choice bears on the power question.

A cathode follower presents a low source impedance. Output triodes pushed toward the region where their grids begin to draw current need a driver that will not sag when the demand arrives, and a follower suits that work. Coupling it directly also removes a capacitor from the joint. Under overload, such a capacitor can take on charge and upset the bias of the stage that follows, so that a loud chord leaves its mark on the quieter bar behind it.

The transformer helps for a related reason: its winding offers a path of low DC resistance. The capacitor across it gives the signal a second route, which is one way of working around a transformer's limits at the frequency extremes. Which limit Brook had in mind is a matter for the schematic.

Phase inversion adds a smaller puzzle. Brook's consumer amplifiers of the mid-1940s and 1950s are said to have used a split-load cathodyne, in which one triode supplies opposite phases of the signal from its plate and its cathode. It is a thrifty circuit, and its balance rests largely on two well-matched load resistors. A restorer working on a 10C should trace how it meets the follower and the transformer before replacing anything around it.

Two comparisons help to place the design. The Brook 12A is back-biased and uses resistor-capacitor coupling, the more conventional road. Experience with a 12A is therefore a poor guide to servicing a 10C. The Fisher 200, an EL34 monoblock, also shunts its driver transformer with a capacitor, but in a different position. Brook had no monopoly on the device. The 10C's character lies in where that transformer sits and what has been built around it.

None of this proves thirty watts. It does show a designer spending tubes, iron and ingenuity on the very conditions that govern how far a pair of 2A3s can be pushed. An idle boast would seldom need so much supporting structure. A sceptic may reply that elaborate circuits also fall short of their ratings, and he would be right.

## What Breaks on the Way

Finding out has a cost. Brook Electronics Inc. of Elizabeth, New Jersey, built the 10C around 1948, on a metal chassis meant to be mounted in a cabinet. One forum member warns that it is not as robust as the turret construction of the Citation amplifiers, and that parts break easily during rebuilds. On a turret board, a component can often be lifted out with little disturbance to its neighbours. Without that protection, removing one bad capacitor may crack the lead of something that was still serviceable.

That changes the outlook for our smoke-stained amplifier. The toasted capacitors need attention before power is applied, yet every joint disturbed in replacing them carries a risk of its own. Photographs before the first cut, a written note of each value and connection, and patience with old insulation are ordinary precautions. Here they may decide whether the job ends with a working amplifier or a longer list of faults. The variac comes afterwards. It is a sensible way to approach first power, but it cannot heal a failed part.

The restorer must also establish which amplifier is on the table:

- **The eleven-tube 10C** was sold individually and requires a separate preamplifier. It uses the 7A4 before the output stage, the 7N7 for bias control, and two rectifiers, a 5U4G and a 5Y3GT.

- **The ten-tube version** was supplied as part of the 10C3 system, with a remote preamplifier. It has a 6J5 before the output stage, a 6SN7GT for bias control and a single 5U4G rectifier.

On paper the substitutions look tidy. The 7A4 and 6J5 are close electrical counterparts on different bases, as are the 7N7 and 6SN7GT. The missing 5Y3GT is the larger difference. It is tempting to suppose that the second rectifier feeds a supply of its own, perhaps one tied to the bias system, but temptation is a bad basis for soldering. Voltages noted from one version should not be applied to the other without checking.

Then comes the matter of stereo. The 10C is a single channel, and one owner observes that another is not easy to find. A forum member thought a mate could be found with time and patience. Both can be true. Anyone hoping for a pair should treat the first amplifier as something that cannot readily be replaced, and let that govern every decision about the soldering iron.

A trap waits even for the lucky buyer. One owner acquired his 10C together with a Brook 4B preamplifier and a set of Western Electric 300B output tubes. The preamplifier makes an obvious companion for an amplifier that needs one. The 300Bs should give him pause, because a 300B has a 5-volt filament where a 2A3 has a 2.5-volt one. That they arrived in the same purchase does not mean they belong in these sockets.

## Sixteen Ohms and a Verdict

At last, testimony from someone who has heard one work. A restorer reports excellent results driving 16-ohm Valencia loudspeakers, and he praises two things: frequency extension and control.

Those are narrower words than old triode amplifiers usually attract, which is to their credit. Nobody writes "control" when he means warmth. Both qualities are also the sort of result this circuit could plausibly produce. Direct coupling from the follower spares one stage a capacitor and the low-frequency phase shift that comes with it. A firmly driven output grid should help a plucked bass string start and stop with its shape intact as the level rises. Triodes, too, have a lower plate resistance than pentodes run without feedback, which favours the damping of a woofer. As for extension, it would speak well of the transformers and of that shunting capacitor, though no pair of ears can divide the credit between them.

The testimony has its limits. It is one restorer's view of one amplifier through one make of loudspeaker, and he does not say how a violin's overtones are coloured or how long a piano note hangs before it fades. Nor does it settle the wattage. At ordinary levels, his loudspeakers may never have called for thirty.

A second installation points the same way. One owner's 10C came with a large horn system: two 15-inch JBL 150-4 drivers in a bass horn, and a Stephens Tru-Sonic driver on a ten-cell horn filled with tar. A forum member suggested that the 2A3s would like horns. The logic is sound. A horn turns more of each watt into sound, so a triode amplifier can spend its evenings well inside its limits, where the argument between 15 and 30 rarely comes up. The tar has its own part to play. It damps the ringing of the horn's cells, a metallic colour that would otherwise sit on top of voices and brass whatever amplifier was driving them.

Where does this leave the number? Explained, though not independently measured. Edinger's article shows that a route to thirty watts was known at Brook. The 10C gives a whole tube to its bias and takes evident trouble over the drive to its output grids. A restorer who has had one running talks about extension and control, which are what such trouble ought to buy. One may still wait for a load resistor and a meter to have their say on a particular eighty-year-old example. The first five of those watts are the purest, and with the right loudspeaker they may be all that anyone hears.

The market cannot agree on a price. One forum member cites a pair of 10Cs selling on eBay for $12,000, and another listing with a reserve well over $10,000; a pair in Australia was once listed on Audiogon at $800. The larger sums buy scarcity, a respected name and an argument that has outlived its maker. Whether they also buy thirty watts is a question that somebody, with new capacitors and a steady hand on the variac, could answer in an afternoon. It is curious how seldom the owners of a famous number seem in a hurry to check it.
