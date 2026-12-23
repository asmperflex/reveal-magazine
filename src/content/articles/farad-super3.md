---
title: "How Quiet Must Twelve Volts Be Before the Rhythm Goes?"
seoTitle: "Farad Super3 review: owners' reports and price"
brand: "farad"
kind: "review"
layout: "essay"
ending: "checklist"
next: "index"
tier: "high"
category: "cables"
product: "Farad Super3"
dek: "A quiet twelve-volt supply accused by one buyer of taking the rhythm away with the noise."
summary: "The strangest complaint made against the Farad Super3 is that it numbs the music. One buyer sent it back."
date: "2026-05-02"
updated: "2026-12-23"
readMinutes: 9
price: "€589 / before VAT"
type: "Linear Power Supply"
pros: ["More open than a supplied switcher", "Firmer bass with a DAC"]
cons: ["Lost drive for some listeners", "A bright, flashing light"]
pull: "Or the noise removed may have been lending an edge that some listeners heard as pace, so that its absence registered as lost drive."
sources: [{"label": "faradpowersupplies.com: super3 115vac 19vdc", "url": "https://faradpowersupplies.com/product/supply/super3-115vac-19vdc/"}, {"label": "faradpowersupplies.com: products overview", "url": "https://faradpowersupplies.com/products-overview/"}, {"label": "faradpowersupplies.com: super3 230vac 7vdc", "url": "https://faradpowersupplies.com/product/supply/super3-230vac-7vdc/#tab-additional_information"}, {"label": "the-ear.net: farad super3 linear power supply", "url": "https://the-ear.net/review-hardware/farad-super3-linear-power-supply/"}, {"label": "Stereo Times: farad super3 power supply with level 2 dc power cables", "url": "https://www.stereotimes.com/post/farad-super3-power-supply-with-level-2-dc-power-cables/"}, {"label": "Head-Fi: chord electronics dave", "url": "https://www.head-fi.org/threads/chord-electronics-dave.766517/page-1842#post-18911819"}, {"label": "Naim Audio Community: stuck a linear power supply on my switch blimey", "url": "https://community.naimaudio.com/t/stuck-a-linear-power-supply-on-my-switch-blimey/34026/895"}, {"label": "What's Best Forum: super3 a supercapacitor lps by farad power supplies", "url": "https://www.whatsbestforum.com/threads/super3-a-supercapacitor-lps-by-farad-power-supplies.29931/page-17#post-1123857"}, {"label": "Audiogon: best linear psu under 1000", "url": "https://forum.audiogon.com/discussions/best-linear-psu-under-1000?sort_order=desc"}, {"label": "rayanintl.com", "url": "https://www.rayanintl.com/products/9cd8725d-70f1-4037-a8b1-9e65b9c57513"}, {"label": "community.volumio.com: rivo power supply lineo5 vs farad super3", "url": "https://community.volumio.com/t/rivo-power-supply-lineo5-vs-farad-super3/70081/8"}]
image: {"src": "../../assets/photos/fade-farad-super3-1.webp", "alt": "Black anodised flanks, ribbed, with a single blue light: the Super3 gives little away about the stack of filtering inside.", "fit": "cover", "tone": "graphite", "credit": "Farad"}
thumb: {"src": "../../assets/photos/fade-farad-super3-1.webp", "alt": "Black anodised flanks, ribbed, with a single blue light: the Super3 gives little away about the stack of filtering inside.", "fit": "cover", "tone": "graphite"}
pen: "Letter from the Forums"
---

The strangest complaint made against the Farad Super3 is that it numbs the music. One buyer sent it back. Others returned to the plastic adapter it had been bought to replace, and heard the beat pick up again. Yet this is, by measurement, a very quiet power supply: an independent Audio Precision test of a 12 V unit delivering 0.5 A put its noise between a maximum of −122 dBV, at 55 kHz, and a minimum of −145 dBV.

Getting there takes some hardware. A custom high-inductance toroidal transformer, double-shielded (the distributor says triple), feeds Schottky rectifiers and a pi-filter input holding more than 50,000 µF of electrolytic capacitance. A first stage of stabilisation charges a bank of supercapacitors, between 1.3 and 3.3 farads depending on output voltage. A fast-transient, low-noise regulator follows, then ultra-low-ESR polymer capacitors and a 47 µF Wima MKS foil part. The distributor counts six pi-filter blocks, spread before and after regulation. All this ends in a barrel plug. Whether the DAC or network switch at the other end can tell is another matter.

## The case against

The Super3 comes from the Netherlands and is meant to replace the wall wart or switch-mode brick supplied with a DAC, streamer, reclocker or switch. The official listing asks €589 before VAT; when it was reviewed in 2021–2022, versions from 5 to 19 V cost €528 and the 24 V, 2.2 A model €576. Upgraded DC cables, fuses and a Furutech rhodium inlet can take the bill higher. It is reasonable to ask what, precisely, the money buys.

The sharpest objection is technical. Farad's marketing, one forum critic argues, makes much of supercapacitors and filtering and passes over the two things that decide how a supply behaves when its load changes: the regulator's transient response and its output impedance. Several farads in reserve sound impressive, but the load meets only the output of whatever stands between that reserve and the connector. The same critic questions the benefit of "ultra-low Vf" Schottky rectifiers and of choke pi-filters.

The objection is fair, and a buyer should know that the specification calls the regulator fast without giving a step response or an impedance curve to show it. A noise reading at a steady half-amp cannot stand in for either.

The second objection is blunter. One Volumio user compared the Super3 with a 5 V iFi Power adapter and judged the Farad better, but "not 10x" better. For Volumio's Rivo, a user considered the cheaper Lineo5, rated at 5 A against the Farad's 3 A, the more sensible purchase. An improvement can be real and still be poor value.

## What the analyser found

A floor between −122 and −145 dBV is very low for a supply rail. It is also an absolute figure: it says that the unit is quiet, and nothing about how much quieter it is than the adapter you would remove.

The other result is less flattering and more interesting. The 12 V sample gave 12.14 V unloaded and 11.8 V at 0.5 A. That is a fall of 0.34 V, a little under three per cent. Divide it by the current and you arrive at an apparent resistance of roughly 0.7 Ω. This is a static sum, not a picture of what the rail does when demand jumps, and most 12 V equipment should regulate its own internal rails and tolerate the drop. Still, the critic who asked about output impedance now has a number to wave.

Inside, regulation happens twice, with the supercapacitors in the middle. Farad's idea is that the bank should act like a battery, holding energy close to the second regulator, without a battery's drawbacks. That second regulator then sets the output. The gold-plated circuit board uses star grounding and a star supply layout, so that return currents meet at a common point instead of sharing paths. A microprocessor watches for short circuits, over- and under-voltage, reversed voltage, excess temperature and surges, with crowbar protection as well. In a box that will often feed something costlier than itself, those precautions are worth paying for.

![Four screws, one blue LED and the model name at lower left. There is no power switch, here or anywhere else.](../../assets/photos/fade-farad-super3-2.webp)

*Four screws, one blue LED and the model name at lower left. There is no power switch, here or anywhere else. Photo: Farad.*

Living with it has its oddities. There is no on/off switch, only a reset control that reboots the microprocessor and briefly cuts the output. The LED is bright, flashes red and blue during start-up, and struck one reviewer as a potential distraction. Even the dimensions disagree: the official listing gives 2.1 kg and 31 × 21 × 9 cm, while review and distributor figures give 1.6 kg and 40 × 130 × 200 mm. Ask the seller before you clear a shelf.

Current is rated at 3 A from 5 to 19 V and 2.2 A at 24 V. Farad states that 3.5 A is available in practice, with 3 A held continuously at 12 V and below but only for some seconds from 15 to 19 V. Anyone powering a hungry 19 V streamer should read that sentence twice. A device that needs 5 A, such as the QNAP NAS that ruled the Farad out for one reviewer, is outside its remit altogether.

<!-- cut -->

## The numbness question

The most troubling testimony comes from people who fitted the Super3 and listened.

The setting is usually the English Electric EE8 network switch, much discussed on the Naim forum. Several users there found that the Super3 flattened transients and left music relaxed, even "numb", beside the EE8's own switch-mode supply or an iFi iPower X. This was the group that produced the returned unit. Another member found the stock adapter faster and more rhythmic. A third ranked the Ferrum Hypsos above the Farad on the EE8, and placed the stock supply above the Farad as well.

That last result should give any advocate of linear power pause. The bundled part, presumably the noisier one, was preferred. If lower noise were the whole story, it should not have been.

One can propose explanations. A supply's output impedance and recovery behaviour may differ from those of the adapter a switch was designed around. Or the noise removed may have been lending an edge that some listeners heard as pace, so that its absence registered as lost drive. Both are guesses, and they point in opposite directions: the first blames the Farad, the second the habit of the ear.

There are reasons to hold the verdict open. Multiple owners report that the unit, and particularly the Level 2 copper DC cable, sounds poor when new and needs from about a week to several weeks to settle; one puts the cable figure at 300 hours. One owner was trying to sell the supply until a direct A/B comparison revealed what it had been contributing. A sceptic will say that long burn-in gives the ear time to adjust, and may be right. The comparison is the more persuasive part of that story, because swapping two supplies back and forth asks less of memory than waiting a month.

Address matters too. One owner found the Super3 clearly superior to a switch-mode supply in one system, and the switch-mode supply better in another location. Mains quality and the network environment are plausible culprits. One user runs the Farad from a power regenerator in the belief that it eases the supply's task; another, with a Furman Elite 15 PF i filtering the mains, was anxious not to rob the Farad of capacity. A result obtained in one house may not travel to the next.

Accessories add their own confusion. Owners trade notes on Synergistic Research Purple and Orange fuses, AudioMagic Supreme and HifiTuning parts. One specifically advises against the HifiTuning Supreme. Another warns that a new fuse can sound unpleasant for days. One found Farad's Level 2 silver cable quicker to settle than the copper, and better at laying out the stage. My advice is dull: judge the supply with its standard 50 cm lead and original fuse, give it a few weeks, and change one thing at a time.

![Round the back: the four-pin output, the red RES indicator, the IEC inlet and heatsink fins. Much of the argument over cables and fuses begins here.](../../assets/photos/fade-farad-super3-3.webp)

*Round the back: the four-pin output, the red RES indicator, the IEC inlet and heatsink fins. Much of the argument over cables and fuses begins here. Photo: Farad.*

## Where it persuades

The favourable evidence is broader than the hostile, and some of it is specific enough to carry weight.

With an iFi Pro iDSD DAC, one reviewer found the Farad more transparent and open than the supplied switcher, with a firmer kick in the bass. Feeding an Ideon 3R reclocker at 8 V, it was credited with lower noise, a deeper image and tauter low frequencies than a basic linear wall wart. That second comparison is the more useful because both contenders were linear; whatever changed cannot be put down to abandoning switch-mode conversion. The extra filtering and double regulation are the obvious candidates.

In a system built around an AfterDark Rosanna network bridge and Master Clock, with Level 2 silver DC leads and a Revelation Audio Labs Precept II mains cable, the Super3 was preferred to AfterDark's own linear supply. The reviewer cited its balance and low noise, the AfterDark tilting towards the upper mids and highs. Against a Keces P3, the Farad was again judged the more even: notes were given a fuller decay, where the Keces pushed the midrange forward. An older £330 sBooster, physically larger, was clearly beaten in timing, width and depth of stage, and image focus.

Note the word timing. It is the very quality the EE8 dissenters found wanting, and it weakens any claim that the Super3 is inherently slow. It may sound slow into some loads and in some systems, which is a narrower charge.

Nor is the EE8 jury unanimous. Several Naim-forum owners keep the Farad on it, with Level 2 silver or copper leads and a Purple fuse. One reports deeper bass and a sound that flows more easily; one partners the switch with Chord Signature Ethernet cable. Another preferred the Farad and EE8 together to a single-box Ansuz PowerSwitch A3. An Uptone EtherREGEN owner, using the Level 2 copper lead, found the pairing better balanced than the Farad had been on the EE8. One listener even put a Super3 on a TP-Link AC2300 router and calls the result exceptional. Several owners describe it as a clear step up from iFi's iPower models, one complaining that the iPower Elite stressed the highs and overblew the bass.

The Chord DAVE offers the most instructive witness, and Farad has taken that DAC seriously enough to develop a separate version with a true negative rail. One owner says the Super3 smooths the DAVE's treble edges and brings out the small gradations of loudness within a phrase. Smoothed edges, to an unsympathetic ear, might be another name for blunted attacks. But a supply that merely dulled the sound should have hidden those gradations, and this listener heard more of them. Another owner found that Chord's Mscaler still earned its place after the power upgrade, though by a narrower margin.

For a digital transport or a Pink Faun or JCAT card, another user suggests that freedom from ripple and sag may make digital cables sound warmer. That is a conjecture, and should be priced as one.

![Ribbed aluminium, rubber feet and a finned heatsink: the unglamorous hardware on which the case for a quieter rail rests.](../../assets/photos/fade-farad-super3-4.webp)

*Ribbed aluminium, rubber feet and a finned heatsink: the unglamorous hardware on which the case for a quieter rail rests. Photo: Farad.*

As for rivals, one Audiogon user passes on the view that the Keces P8 is good but short of the Farad's sound, and would choose it only if its two 4 A outputs, or 8 A total, were needed. Secondhand forum opinion puts the Farad above Teddy Pardo. Uptone's JS-2 and Mojo Audio's Illuminati V3 come up in the same sub-$1,000 conversations, where some testimonials favour the Farad. Its own stablemate, the Super6, is described by one forum member as weightier in tone, with a deeper stage and a more analogue character, though the same account grants the Super3 good clarity and low noise.

## The verdict, with reservations

So can a cleaner rail subtract something music needs? It can evidently change what some listeners take to be rhythm, and the reports from the EE8 are too numerous to wave away as impatience. They are also too dependent on system and place to convict the design.

On the strength of the reported evidence, I come down mostly in its favour for DACs, reclockers and bridges drawing comfortably within its limits. The two-year warranty helps. For a network switch, and the EE8 above all, I would insist on a home trial with a right of return, several weeks of running, and a comparison, as blind as you can manage, with the adapter already in the drawer.

That adapter is the Super3's most awkward rival, because it came free and nobody chose it for its sound. If it still keeps better time in your room, keep it, and don't be embarrassed. The listeners who called the Farad numb and those who heard a DAC's phrasing open up were both describing what happens when something is taken away. Only at home, with your own records, will you learn whether you miss it.
