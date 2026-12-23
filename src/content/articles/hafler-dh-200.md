---
title: "What Does a Signal Meet Inside a Hafler DH-200?"
seoTitle: "Hafler DH-200 review: owners' reports"
brand: "hafler"
kind: "review"
layout: "essay"
ending: "night"
next: "cards"
tier: "high"
category: "amplification"
product: "Hafler DH-200"
dek: "A kit that moved part of the quality control from the production line to the kitchen table."
summary: "The signal arrives at an electrolytic capacitor, which is an unpromising start, since this is the part an owner with a soldering iron is likeliest to bypass or swap for film. It passes to a dual differential input stage, arranged to treat the positive and negative halves of the waveform alike, though symmetry on a schematic guarantees nothing about the particular transistors on a particular board."
date: "2026-10-23"
updated: "2026-12-23"
readMinutes: 9
type: "Power Amplifier"
pros: ["Easy to maintain and modify", "A kit whose quality the owner can check"]
cons: ["Noise and offset figures are modest", "Lateral devices are not interchangeable with ordinary ones"]
pull: "Owners praise these measures, and as maintenance they are easy to defend."
sources: [{"label": "Stereophile", "url": "https://www.stereophile.com/solidpoweramps/512/index.html?qt-related_posts=3#qt-related_posts"}, {"label": "Stereophile: advice hafler dh 200 turn transient", "url": "https://stereophile.com/content/advice-hafler-dh-200-turn-transient"}, {"label": "diyAudio: hafler homies", "url": "https://www.diyaudio.com/community/threads/hafler-homies.437702/"}, {"label": "Audiogon: difference btw hafler dh 200 and dh 220", "url": "https://forum.audiogon.com/discussions/difference-btw-hafler-dh-200-and-dh-220?sort_order=asc"}, {"label": "AudioKarma: hafler dh 200 high offset", "url": "https://audiokarma.org/forums/threads/hafler-dh-200-high-offset.1072691/#post-17446753"}, {"label": "diyAudio", "url": "https://www.diyaudio.com/archive/blogs/comments/comment3127.html#comment2660"}, {"label": "archive.org: ETI1980 02February djvu.txt", "url": "https://archive.org/stream/ETIA1980/ETI%201980-02%20February_djvu.txt"}, {"label": "vintagetechnologyarchive.com", "url": "https://vintagetechnologyarchive.com/audio/hafler/dh-200/"}]
image: {"src": "../../assets/photos/fade-hafler-dh-200-1.webp", "alt": "Black fascia, white lettering, an amber lamp and a red switch at lower right: the front panel gives little away", "fit": "cover", "tone": "graphite", "credit": "vintagetechnologyarchive.com"}
thumb: {"src": "../../assets/photos/fade-hafler-dh-200-1.webp", "alt": "Black fascia, white lettering, an amber lamp and a red switch at lower right: the front panel gives little away", "fit": "cover", "tone": "graphite"}
pen: "Letter from the Forums"
---

The signal arrives at an electrolytic capacitor, which is an unpromising start, since this is the part an owner with a soldering iron is likeliest to bypass or swap for film. It passes to a dual differential input stage, arranged to treat the positive and negative halves of the waveform alike, though symmetry on a schematic guarantees nothing about the particular transistors on a particular board. These changed during production: MPS8099 and MPS8599 inputs with BC546 and BC556 current sources in early units, 2N5551 and 2N5401, or 2N5550 and 2N5400, later. Next comes a voltage amplification stage, symmetrical again, built with Darlington pairs to ask less current of what precedes it. Here the doubt is heat and age among small-signal devices.

A driver stage running in class A follows. It conducts always, never handing over from one half to the other, which is sound practice and also one more place where something is permanently warm. It drives two pairs of Hitachi lateral MOSFETs per channel, biased into class AB and fed from rails of roughly ±60V. Last, on the way to the loudspeaker, stands a fuse. It sits inside the feedback loop, where the amplifier can correct for some of the fuse's own misbehaviour, provided the fuse is intact, the rating is right and the loop has gain to spare.

Outside, there is a plain metal case. No meters, no level controls. It says very little about any of the above. Should it be trusted?

## The case against

The DH-200 was Hafler's second product, after the DH-101 preamplifier, and it was reviewed in 1979 and 1980. David Hafler's aim was an affordable amplifier without unnecessary features, one that would bring MOSFET output devices within reach of ordinary buyers. It could be had factory-assembled or as a kit. The kit was meant to lower the price. It also moved part of the quality control from a production line to a kitchen table.

That is the first difficulty for anyone assessing one today. Professional reviewers noted at the time that construction quality in kit form could vary, and the years since have not improved poor wiring or a dry solder joint. Two examples with the same name on the front may differ in ways that matter. When one misbehaves, the builder's handiwork becomes a second suspect alongside the circuit.

The second difficulty is DC offset. The PC-6 driver boards carry no adjustment for it. Bias can be set, using the trimpot marked P1 near Q9, and is typically placed at about 250 to 260mA per rail. Offset is whatever the parts and their matching produce, typically 30 to 50mV in stock form. That is no emergency, but it is a figure the owner can measure and cannot trim.

Heat is the third. HiFi-Stereo, writing in January 1980, observed that after the preconditioning required by the Federal Trade Commission, the top cover had become fairly hot directly above the output transistors. The test is a punishing one, and domestic listening is usually kinder. Still, the observation argues for open air above the case.

The exhibits become more serious with age. One owner suffered a turn-on noise that destroyed drivers in a pair of Infinity loudspeakers, then received a repair quote of $450, the reason given being that the output transistors were no longer available. Another reported a sharp pop through the speakers at switch-off and suspected the disc capacitors across the power switch. A third enthusiast, working on a unit with bad main filter capacitors, found the transformer humming. Failures have also been traced to the small transistors, Q9, Q8, Q11, Q12 and Q13 among them, and to the bias transistors, with high DC offset or bias trouble as the result.

These are individual cases, not failure rates. They show where to look first.

The output devices need a paragraph to themselves. Lateral MOSFETs are awkward to replace, counterfeits are common, and matched pairs must stay together. There is also a specific trap. The 2SK133 and 2SJ48 look like close relations of the 2SK134 and 2SJ49, but they are rated at 120V and are not safe substitutes here. Rails of ±60V already span 120V, and mains variation can carry them to ±64V. A repairer who treats the two families as interchangeable has left no margin, or less than none.

![Finned heatsinks flank the brushed black fascia, with an amber lamp, a red rocker switch and four rubber feet below](../../assets/photos/fade-hafler-dh-200-2.webp)

*Finned heatsinks flank the brushed black fascia, with an amber lamp, a red rocker switch and four rubber feet below. Photo: auralhifi.com.*

<!-- cut -->

## The evidence turns

So much for suspicion. The measurements are harder to dismiss.

Hafler rated the DH-200 at 100 watts continuous per channel into 8 ohms, from 20Hz to 20kHz with both channels driven, and at 150 watts into 4 ohms. On the test bench, at full rated power into 8 ohms, total harmonic distortion measured 0.014% at 1kHz and 0.009% at 6.3kHz. At 100Hz it rose to 0.073%, the weakest of the set, though still under a tenth of one per cent.

The one-watt figures are more interesting, because a watt or thereabouts is where much listening takes place, and where a class AB output stage can betray the handover between its two halves. A poorly biased design often shows its worst behaviour there. This one returned 0.004% at 1kHz and 0.007% at 6.3kHz, with 0.064% at 100Hz. The midband and treble results give no sign of a crossover problem, and lateral MOSFETs running with a healthy standing current are a plausible reason. Transient intermodulation distortion, a great preoccupation of that period, was below 0.1%.

Bandwidth needs a more careful reading. ETI's 1980 figures were taken with tone controls in circuit, which means a preamplifier was in the chain. With those controls centred, response was 3dB down at 1.5Hz and at 117kHz in the left channel, 120kHz in the right. With them defeated, the upper limits fell to 63kHz and 62kHz. Either way the audible band is amply covered, but the shift is the preamplifier's doing, and the numbers should not be quoted as the DH-200's alone.

Power held up well. Maximum clipping power, measured to IHF-A-202, was 147 watts, or 1.67dB of dynamic headroom. In practical terms, a brief peak has somewhere to go beyond the 100-watt rating before the waveform is flattened. The transformer, which one forum member estimates at 400 to 450VA, and the pair of 10,000µF, 75V filter capacitors are the parts responsible for holding those rails up. The estimate is only an estimate, but the measured output is consistent with a supply that was not an afterthought.

Output impedance measured 0.15 ohms at 1kHz, which works out to a damping factor of a little over 50 against a nominal 8-ohm load. That is respectable control of a woofer without being remarkable, and it means the loudspeaker's impedance curve will have only a modest influence on tonal balance. Noise and hum, referred to one watt into 8 ohms, stood at 58dB down unweighted and 79dB down A-weighted. The gap between those numbers suggests that much of the residue lies where the ear is less sensitive, probably at low frequencies. Anyone with very sensitive loudspeakers should listen for it from the usual chair, with nothing playing, before paying.

One practical detail counts in the designer's favour. The stock 2-amp output fuses came with 5-amp alternatives, to be fitted where low-impedance loads make severe demands. The choice is a real one. The smaller value guards the loudspeaker more closely; the larger one lets current flow when a difficult load asks for it. An owner buying second-hand should find out which is installed, and should not assume that whatever is in the holder was chosen with any thought.

The bench, then, finds a competent and rather serious amplifier. It cannot say what one sounds like after decades, or after somebody else's repairs.

![Cover off: the central transformer, two grey filter capacitors and circuit boards within the finned black aluminium heatsink chassis](../../assets/photos/fade-hafler-dh-200-3.webp)

*Cover off: the central transformer, two grey filter capacitors and circuit boards within the finned black aluminium heatsink chassis. Photo: stereonet.com.*

## Witnesses

Listening testimony is weaker evidence than a distortion analyser provides, but it addresses a different question, and it becomes useful when the circumstances are stated.

The first witness drove Klipsch Cornwalls and found the DH-200 cleaner, punchier and more articulate than a Soundcraftsmen A-2502. An efficient loudspeaker of that kind spends much of its life on very little power, so the one-watt behaviour described above is directly relevant, as is any hum or hiss. The low midband distortion at that level offers a reasonable basis for "cleaner". "Punchier" may owe something to the supply and the headroom, although a contest between two old amplifiers is also a contest between their states of repair.

The second witness is more instructive. With the DH-101, Hafler's own preamplifier, this owner heard harshness; with a tube preamplifier built around the 12AU7, the combination was much better. The natural temptation is to blame a transistor power amplifier for a hard sound. Here the amplifier stayed put and the complaint left with the preamplifier. That is one system and one pair of ears, but it is a caution against judging the DH-200 by whatever happens to be feeding it.

A third ran Vandersteen 2Bs and reported wonderful music over many years, with an important qualification: the amplifier had been given a Musical Concepts modification. The same firm's replacement driver boards are frequently recommended as a substantial upgrade, and replacing the boards changes much of the circuit traced at the head of this article. Such testimony supports the chassis, the supply and perhaps the output devices. It tells us little about the stock amplifier.

A fourth preferred it with sensitive 16-ohm loudspeakers possessing an excellent midrange, and judged that the amplifier complemented them. A 16-ohm load draws half the current of an 8-ohm one at the same voltage, so the output devices and fuses have an easier time, while the available power is lower than the 8-ohm rating. For an efficient speaker that may be no hardship. The virtue reported lay partly in the loudspeaker's midrange, which the amplifier was wise enough, or plain enough, to leave in charge.

The smaller interventions have a modest logic to them. Cleaning oxidised MOSFET pins restores a proper contact. Replacing the input electrolytic with a film capacitor, or bypassing it, alters the first component the signal meets. Renewing old electrolytics elsewhere addresses parts that wear with time, including the two large ones implicated in that humming transformer. Owners praise these measures, and as maintenance they are easy to defend. Claims about how much each one changes the sound should be held more loosely. Whatever is done, offset and bias ought to be measured before a valued loudspeaker is connected.

At this point the sceptic has to give ground. The circuit is more carefully arranged than an affordable kit might lead one to expect, the measurements are good, and several owners in quite different systems found reasons to keep listening. The verdict on any single unit still depends on who soldered it, who has repaired it since, and whether its original Hitachi devices are alive.

## What the successor does better

Hafler's own answer came in the DH-220. It has a slightly larger transformer, larger filter capacitors and better bypass capacitors, and owners generally regard it as an upgrade with a smoother sound. The changes give that judgement something to rest on: more reserve in the supply, and better local support for the circuit at high frequencies, where bypass parts do their work. They do not prove it. One owner put the improvement at "8.14 percent better", a figure whose precision is the joke. Another, without the arithmetic, simply found the DH-200 the less smooth of the two.

Stereophile, for its part, allowed that the DH-200 was a fine-sounding 100-watt MOSFET design while declining to call it "the world's finest-sounding amplifier". Smart Devices took the idea further in the 2X150VT, a modernised DH-200 with an improved power supply and precision components, which tells us where someone who knew the design saw room for work.

With condition equal and verified, then, the DH-220 is the one to buy. But condition is seldom equal, and a sound DH-200 is a better purchase than a neglected successor. David Hafler saved his customers money by trusting some of them to finish the job themselves. Decades on, that trust is still what a buyer has to inspect: lift the cover, and the first thing to judge is a stranger's soldering.
