---
title: "Ring, ladder, filter: four ways to build a summit DAC"
kind: "philosophy"
layout: "gallery"
ending: "brief"
next: "feature"
tier: "ultra"
category: "digital"
stage: "graphite"
dek: "dCS, MSB, Wadax and CH Precision all claim to have rethought conversion. Two of them still rely on off-the-shelf chips. The real argument is about where the arithmetic happens."
summary: "Four houses, four convictions about turning samples into voltage: the dCS Ring DAC, MSB's discrete ladder, Wadax's error-correcting processor and CH Precision's PEtER interpolation. What the measurements, the reviews and the owners on Audiogon and What's Best Forum actually say."
date: "2026-12-14"
updated: "2026-12-18"
readMinutes: 5
houses: ["dcs", "msb-technology", "wadax", "ch-precision"]
image: {"src": "../../assets/photos/fade-dcs-vivaldi-apex-board.jpg", "alt": "The discrete Ring DAC board inside the dCS Vivaldi Apex", "fit": "cover", "tone": "graphite", "credit": "dCS, via Moon Audio"}
sources: [{"label": "Hi-Fi News: dCS Vivaldi Apex DAC lab report", "url": "https://www.hifinews.com/content/dcs-vivaldi-apex-outboard-dac-lab-report"}, {"label": "Audiophile Style: MSB Select DAC product page", "url": "https://audiophilestyle.com/polestar/dacs/msb-technology-select-dac-reviews-r283/"}, {"label": "The Audio Beat: Wadax Atlantis Reference DAC review (2020)", "url": "https://www.theaudiobeat.com/equipment/wadax_atlantis_reference.htm"}, {"label": "Stereophile: CH Precision C10 D/A processor review (2025)", "url": "https://stereophile.com/content/ch-precision-c10-da-processor"}, {"label": "Audiogon forum: MSB Select vs dCS Vivaldi Apex vs Wadax Atlantis Reference (2023)", "url": "https://forum.audiogon.com/posts/2548147"}, {"label": "What's Best Forum: what is different about the Wadax design?", "url": "https://whatsbestforum.com/goto/post?id=812159"}]
---

Here is the awkward fact behind the most expensive digital converters in the world: two of the four houses that sell themselves on having reinvented conversion still use bought-in chips. CH Precision's C10, a $95,000 two-box processor, runs on sixteen Burr-Brown PCM1704s, a 24-bit ladder chip discontinued in 2007. Wadax's $145,000 Atlantis Reference uses four DAC chips in a dual-differential array. Only dCS, with its Ring DAC, and MSB, with its discrete ladder modules, build the voltage-making element themselves.

So the question is not chip or no chip. It is where each house believes the damage is done: in the switching elements, in the resistors, in the error between samples, or in the reconstruction filter. The four answers sound different, and owners argue about them with real heat. On Audiogon in 2023, one member called Wilson loudspeakers with a full dCS Vivaldi stack "the worst combination", while suggesting neutral designs such as YG or MBL suit it better. On What's Best Forum, one member wrote of having heard many Vivaldi stacks and never liking one; another found Wadax "a different beast".

The spread of prices tells its own story. The Vivaldi Apex DAC alone is £33,000 in Britain; CH's C10 is $95,000 before its $6,000 Ethernet and $3,000 USB modules; the Wadax costs $145,000, and $221,495 with its matching server, as The Absolute Sound's figures quoted on Audiogon show. None of these houses publishes a comparison with the others, and the forums rarely manage a fair one: dealers seldom hold all four at once. What follows sets each conviction against what the lab benches and the owner threads have actually recorded.

<!-- cut -->

## dCS: spread the error

The Ring DAC replaces a single converter with an array of identical current sources, switched by dCS's own logic so that no element is favoured; small mismatches become low-level noise rather than distortion tied to the signal. The measurements show the discipline. In Hi-Fi News's lab report on the Vivaldi Apex DAC (£33,000), distortion was 0.00004% at 1kHz and 0dBFS, A-weighted signal-to-noise 117.1dB, and resolution held within ±0.3dB at −120dB. Output reached 5.885V from a 480 milliohm source, which the magazine judged ideal for driving power amplifiers directly. Six filters are offered, from 108dB stopband attenuation down to 7.3dB, plus minimum- and linear-phase options.

The caveat is honest too. Hi-Fi News described the Apex as "small, steady improvements" over the Vivaldi of 2013, and noted that correlated jitter rose to 120 picoseconds once random phase noise was removed, exposing low-frequency sidebands. The Ring DAC is a mature idea refined, not a new one.

## MSB: make the ladder itself

MSB's position is that the ladder, the oldest conversion architecture, is still the right one if you build it from discrete parts. The Select DAC carries eight of the company's Hybrid DAC modules in a fully balanced, ultra-high-precision discrete ladder architecture, decoding PCM and native DSD, with output circuitry meant to drive amplifiers directly. That description is MSB's own; independent measurements of the Select are scarce, and Reveal found no owner comparison against the Ring DAC detailed enough to report. The Audiogon thread that set the Select against the Vivaldi Apex and the Atlantis ran to fourteen posts and contains no listening verdict on the MSB at all.

## Wadax: correct the arithmetic

Wadax treats conversion as computation. Its musIC feed-forward error correction, according to The Audio Beat, needs processing power of 12.8GB per second and 128-bit internal resolution before the four DAC chips are asked to do anything. The rest is power supply: three chassis, ten purpose-wound transformers, 23 circuit boards and a quoted rail noise of 0.5 microvolts, for a total of 172 pounds. Roy Gregory's conclusion was that "this DAC doesn't sound digital", but not analogue either: something else entirely.

Owners and dealers' clients echo that verdict. The Audiogon thread's author, who came from an EMM Labs DA2, treated the Atlantis as the baseline the other two had to beat. Another member in the thread likened it to good vinyl or analogue. On What's Best Forum, a listener who heard it in Munich described clarity, solidity and a natural, tape-like flow, while another argued that dCS and Wadax simply take different approaches and that Wadax comes much closer to unamplified live music.

## CH Precision: rebuild what lies between the samples

CH's conviction lives in its PEtER algorithm, short for Polynomial Equations to Enhance Resolution. As Jim Austin explained in Stereophile, it keeps every original sample and inserts new points by spline interpolation, which has much more compact support than the textbook sinc filter and so smears transients less in time. The C1.2 upsamples to 705.6 or 768kHz; the C10 applies PEtER a second time per channel for a further 16×, then feeds eight PCM1704s per channel in what CH calls its DSQ Phase Array. A single third-order Bessel filter removes the residue.

Austin heard more depth and a greater sense of ease than from the C1.2: modest but audible. Austin also recorded something makers rarely print: a firmware update bricked the pre-release review unit, which then needed dealer or factory service.

## What the argument leaves out

One What's Best Forum member offered the cold shower. In that member's comparison, a Studer A80 playing a master tape and the same signal run through a Playback Designs analogue-to-digital converter and MPD-8 DAC were inaudibly different in real time. Another argued that high-priced multi-box digital sources often show "mediocre differences if any at all". Both are minority positions in threads full of enthusiasm, but they are worth carrying into a dealer's room.

## Choosing a philosophy

The pairing question is the useful one. If the loudspeakers already lean bright or forensic, the Audiogon warning about Wilson and Vivaldi suggests listening for density before air. If the system is warm, the Ring DAC's poise may be exactly the correction needed. Wadax costs the most and draws the strongest praise in the threads we read, but from a small group of listeners. CH offers the deepest upgrade path, from external clock to external supply, and the firmware dependence that comes with it. Read the house reviews for detail: [dCS Vivaldi Apex](/digital/dcs-vivaldi-apex/), MSB Select DAC II, Wadax Atlantis Reference and [CH Precision C10](/digital/ch-precision-c10/).
