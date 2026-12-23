---
title: "Forty-Eight Latches and Some Room for Improvement"
seoTitle: "dCS Vivaldi review: owners' reports and price"
brand: "dcs"
kind: "review"
layout: "classic"
ending: "night"
next: "house"
tier: "high"
category: "digital"
product: "dCS Vivaldi"
dek: "A converter that shuffles its own latches so that small errors never settle, and that has been improved more than once."
summary: "A mason working with irregular stone does not pretend that the stones are alike. One is a little long."
date: "2026-11-19"
updated: "2026-12-23"
readMinutes: 9
price: "$34,999 / DAC alone, US"
priceUsd: 34999
type: "Reference DAC"
pros: ["Very low distortion measured", "A choice of filters, and a mapping system that spreads small errors"]
cons: ["Dim small buttons without backlight", "Some listeners prefer rivals for musical character"]
pull: "Ease is a modest word and a useful one."
sources: [{"label": "dcsaudio.com: mqa vivaldi update released", "url": "https://dcsaudio.com/edit/mqa-vivaldi-update-released"}, {"label": "dcsaudio.com: apex upgrade", "url": "https://dcsaudio.com/apex-upgrade"}, {"label": "The Absolute Sound: an impressive debut the new dcs vivaldi", "url": "https://test.theabsolutesound.com/articles/an-impressive-debut-the-new-dcs-vivaldi/"}, {"label": "Stereophile: dcs vivaldi digital playback system measurements", "url": "https://stereophile.com/content/dcs-vivaldi-digital-playback-system-measurements"}, {"label": "The Absolute Sound: dcs vivaldi version 20", "url": "https://www.theabsolutesound.com/articles/dcs-vivaldi-version-20/"}, {"label": "Audiogon: considering adding a dcs rossini apex dac and clock vs vivaldi vs moon", "url": "https://forum.audiogon.com/discussions/considering-adding-a-dcs-rossini-apex-dac-and-clock-vs-vivaldi-vs-moon?sort_order=desc"}, {"label": "What's Best Forum: dcs vivaldi or wadax studio dac or others", "url": "https://www.whatsbestforum.com/threads/dcs-vivaldi-or-wadax-studio-dac-or-others.42828/#post-1154164"}, {"label": "Naim Audio Community: dcs varese", "url": "https://community.naimaudio.com/t/dcs-varese/38632/72"}, {"label": "Audiogon: dcs vivaldi dac certified pre owned in silver da converters", "url": "https://www.audiogon.com/listings/lisb8ee7-dcs-vivaldi-dac-certified-pre-owned-in-silver-da-converters"}, {"label": "taiyoinc.jp: vivaldi apex dac v2", "url": "http://www.taiyoinc.jp/download/manual/dcs/img/vivaldi-apex_dac_v2.1.pdf"}, {"label": "apps.apple.com: dcs vivaldi 2 0", "url": "https://apps.apple.com/us/app/dcs-vivaldi-2-0/id1129127762"}]
image: {"src": "../../assets/photos/fade-dcs-vivaldi-dac-1.webp", "alt": "Silver casework, a black display reading VIVALDI DAC, five small buttons and a round knob: the front gives little away about the latches behind it.", "fit": "cover", "tone": "graphite", "credit": "dCS"}
thumb: {"src": "../../assets/photos/fade-dcs-vivaldi-dac-1.webp", "alt": "Silver casework, a black display reading VIVALDI DAC, five small buttons and a round knob: the front gives little away about the latches behind it.", "fit": "cover", "tone": "graphite"}
pen: "The Ledger"
---

A mason working with irregular stone does not pretend that the stones are alike. One is a little long. One has a soft face. One carries a seam that will open in a hard winter. He cannot order better geology, so he varies the placement: each course breaks the joints of the course below, and no weakness sits on top of another until the two become a crack.

The dCS Vivaldi DAC treats its own parts in much this way. Its converter is built from latches and precision resistors, 48 single-bit latches to a channel, and no manufacturing process makes 48 of anything identical. Under a fixed assignment, each small error would return every time the signal asked for the same value. It would then follow the music, and the ear is good at noticing things that follow the music. So an algorithm, the Mapper, varies which elements do the work. The imperfections remain, but they are denied a pattern.

The wall went up in 2012. The mason has been back twice since, first with new instructions and then with new stonework.

## Load Distributed

The Vivaldi succeeded the Scarlatti at the top of the dCS range and came in four boxes: Transport, Upsampler, Master Clock and the DAC considered here. The DAC alone was priced at $34,999 to $35,999, the full stack at roughly $108,500 to $110,000.

Its conversion scheme, the Ring DAC, is dCS's own, and here it reached its third generation. Incoming audio is oversampled, digitally filtered and re-encoded as five bits of noise-shaped data, which the Mapper distributes across the array. The latch outputs drive balanced currents through the resistors, and a balanced mixing amplifier and filter stage combines them into the analogue signal. Many nearly equal elements share the load. Their differences, which might have emerged as distortion tied to the signal, are broken up before they can.

The Scarlatti used 12 quad-latches; the Vivaldi uses 48 discrete ones. Multiply it out and the number of switching elements is the same. What changed is the grouping, and with it the Mapper's raw material: single stones where there had been blocks of four. The platform around them combines FPGA, DSP and microcontroller chips running code written by dCS, with 200 times the computing power of its predecessor's.

The results show where this method ought to show them, at low level. On the original hardware, linearity error was reported as nonexistent below –120dBFS, and jitter sidebands on a 24-bit J-Test sat at –142dB. Channel separation exceeded 125dB below 1kHz and was still 118dB at 20kHz. The specification adds spurious responses better than –105dB from 20Hz to 20kHz, and residual noise better than –113dB over the same band, unweighted, at the 6V setting.

Timing has its own provision: a redesigned multi-stage phase-locked loop with an auto-clocking mode, three word-clock inputs and one output. Digital and analogue sections have separate power circuits with multi-stage regulation, and the supplies were improved to run cooler. Consumption is 23W typical and 30W at most.

The enclosure is machined aluminium with tuned acoustic damping panels. It measures 444mm wide, 435mm deep and 151mm high, and weighs 16.2kg. Movable feet allow three-point support, a help on any shelf that is not quite true.

Against the Scarlatti, the Vivaldi measured better in almost every respect. Heard beside it, the newer machine was credited with markedly greater timbral fidelity and a greater sense of speed. The first has a plausible cause. The quiet upper harmonics that tell an oboe from a clarinet lie well below the fundamental, and they are the first thing a level-dependent error would discolour. The second is harder to assign to any single part, and is better left as an impression.

<!-- cut -->

## Alterations to a Standing Building

A conventional converter chip is finished when it leaves the foundry. The Ring DAC board carries twin FPGAs, and the Mapper algorithms inside them can be rewritten. dCS had left itself a door for return visits.

It used that door in 2017. Version 2.0, a revision of software and hardware, introduced two Mappers running at 6MHz, with Maps 1 to 3 selectable by the user. It also brought a fifth DSD filter, DSD128 over USB and dual AES, and output levels of 0.2V and 0.6V alongside the original 2V and 6V. The rule for laying the stones had been rewritten, and the owner was given a say in which rule applied.

APEX, the second visit, went into the masonry itself. The Ring DAC circuit board was reconfigured. Its reference supply was modified for lower output impedance, so that it should be less disturbed by the demands the latches make on it. The filter and summing stages were revised, and the output stage is all new. Symmetry in the summing stage was improved, which matters because a balanced circuit rejects shared errors only as far as its two halves agree. dCS claims that linearity improved by more than 12dB.

That figure is the maker's. Other changes have been measured independently of the claim:

- **Balanced output impedance:** 1.3 ohms, against 2.3 ohms for the original (the earlier figure included 6ft of cable).

- **Single-ended output impedance:** unchanged at 51 ohms.

- **THD plus noise:** 0.00026 per cent at 1kHz, full scale, on the 6V setting.

- **Channel separation:** above 125dB up to 3kHz, where the original held that figure only to 1kHz.

At the top of the audioband, separation is 113dB against the original's 118dB at 20kHz. Not every number moved in the flattering direction, though a leak that small is unlikely to trouble anyone's stereo image.

![A later version of the model, seen from the rear: balanced and unbalanced analogue outputs, AES, SPDIF and BNC digital inputs, USB, and an IEC mains inlet.](../../assets/photos/fade-dcs-vivaldi-dac-2.webp)

*A later version of the model, seen from the rear: balanced and unbalanced analogue outputs, AES, SPDIF and BNC digital inputs, USB, and an IEC mains inlet. Photo: audioexcellence.ca.*

The rear panel assumes an owner with a good many sources. Four AES/EBU inputs can be used in dual pairs for PCM up to 384kHz and for DSD encrypted by dCS. Three SPDIF inputs, two on RCA and one on BNC, are joined by a Toslink, an SDIF-2 and an asynchronous USB port that accepts PCM to 24/384 and DSD over PCM. A variable digital volume control allows the DAC to drive a power amplifier directly. The heaviest load dCS permits is 600 ohms, and it recommends 10k to 100k ohms.

Filters are the furniture an owner can rearrange. APEX units offer up to six for PCM and five for DSD. Filter 1 is flat to just below the Nyquist frequency and then falls quickly. With 192kHz data, Filter 5 is 6dB down at 40kHz and Filter 6 is 6dB down at 55kHz. Each strikes a different bargain between bandwidth and behaviour in time, and dCS leaves the choice to the listener.

New units include APEX. Existing owners were offered it at £6,000, and the DAC was later listed at £33,000 in that form.

## What the Accuracy Sounds Like

Opinions of the Vivaldi come from particular rooms and particular chains, and they do not cancel one another out.

John Atkinson of *Stereophile* found an increased sense of ease, particularly with material transcoded to DSD, and judged the Vivaldi better than the MSB Diamond DAC IV it replaced. Ease is a modest word and a useful one. It describes the absence of a small strain, the kind a listener may identify only once it has gone. A converter that keeps its errors from following the signal has a reasonable mechanism for producing it. A mechanism is not a proof.

The measurements complicate matters. The Electrocompaniet ECD-2 and the NAD M51 came almost as close on the test bench, yet the Vivaldi's ease still set it apart, and was the thing its reviewer was reluctant to give up. Either the remaining differences on paper are audible, or something is at work that the usual figures do not isolate.

The company it has kept varies widely. In one review system the DAC drove a Krell S-1500 power amplifier directly into B&W 802 loudspeakers, with its own volume control doing the work of a preamplifier. The low output impedance earns its keep there, since nothing else stands between the converter and the cable. In another, the full stack fed a Constellation preamplifier, Centaur monoblocks and Rockport Altair speakers. At a dealer demonstration the front end played into Wilson Audio loudspeakers through far more expensive amplification, and was not shown up by it.

One owner ran a Vivaldi in a Naim 552/500 system before moving away from Naim, and placed the Rossini and everything above it well clear of the Linn Klimax DS. Another, who now runs a Vivaldi, also kept a Linn KDS upgraded to Organik and Utopik, and calls it a stellar one-box streaming DAC. Both views can stand.

The harder comparison is within the family. One owner heard the Vivaldi DAC, clock and upsampler as a clear step up from the Rossini and clock in weight, soundstage size and resolution, but guessed that the gap from Moon to Rossini was the greater one. That comparison also changes the number of boxes, so the Upsampler's share of the credit cannot be separated from the DAC's. Another owner found the Vivaldi slightly more dynamic, on a considerably higher-end system, and suspected that a lesser one might not expose the difference.

Then the charge against. One listener, JDMIII, found the dCS too analytical and too harsh in his system, and preferred both Wadax units to the Rossini and the Vivaldi. Another heard even the top dCS as a little artificial. Ron Resnick puts the Vivaldi in the "accuracy camp" and prefers the Varese, Wadax or MSB for what he calls "musical character". That is not a measurement, but it is a report of something, and it should not be waved away. A converter can be very linear and still present an instrument in a way that a given listener, with given speakers, does not wish to live with.

Others hear the opposite. One listener describes dCS as very natural and neutral, with no need of room tweaking; another holds that loudspeakers are the real difficulty in a room. When a dealer set a Wadax Studio against a Rossini APEX, all five listeners preferred the dCS. The Vivaldi was not in that contest, so it settles nothing here, except that the preference does not run one way.

On APEX itself, an owner named Rene reported more blackness, sharper focus and sturdier, more stable placement of instruments. If a stiffer reference supply and a more symmetrical summing stage do their work, this is roughly where one would expect to hear it: in the quiet between notes, and in images that hold their position. It remains one owner's account of one upgrade.

## Who Should Not Buy It

![A later version of the model, with front display, five buttons and round knob, and XLR, BNC and USB connectors at the rear.](../../assets/photos/fade-dcs-vivaldi-dac-3.webp)

*A later version of the model, with front display, five buttons and round knob, and XLR, BNC and USB connectors at the rear. Photo: dCS.*

Anyone who shares Mr Resnick's priorities should hear the Wadax and MSB alternatives first, along with the Varese, which has been described as essentially two Vivaldi DACs in mono mode with twice the sampling range. The Esoteric Grandioso N1, MSB Cascade and Palisade, T+A SDX 3100 HV and an Ideon stack have also been put forward at this level.

If the rest of the system is modest, hesitate. What separates this DAC from the Rossini may not survive the amplifier and loudspeakers that follow it.

Patience is a requirement too. Settling on filter and Upsampler options can take days of tinkering. When applying the MQA update, owners of both boxes must update the DAC and Upsampler together, or communication between them will fail.

Domestic matters count for more than the price might suggest. The small buttons and their labels have no backlight, which makes them awkward in a dim room, and the remote is no better lit. The four boxes together weigh about 148lb, and one enthusiast has warned that moving to the stack means redoing the entire rack.

On the used market, establish whether the unit is an APEX before discussing money. One forum contributor advises buying nothing else, and calls the change substantial enough that he would not want to go back.

Some will object to the company and not the circuit. The GoldenSound controversy, concerning dCS's conduct over the Bartók, has been given as a reason to stay away. Others note that dCS apologised and regard the matter as resolved. Buyers will weigh that for themselves.

What remains is a narrower group than the price alone would select: people with a system able to show small differences, the patience to choose among filters and Maps, and a settled liking for accuracy. To them the Vivaldi offers a converter that begins by admitting its parts are not perfect, and has twice been rebuilt by people who evidently thought the same of their own work. A mason can tell you that a wall is true. He cannot tell you whether you will be happy living behind it.
