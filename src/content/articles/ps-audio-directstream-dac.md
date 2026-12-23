---
title: "This DAC Was Never Finished"
seoTitle: "PS Audio DirectStream DAC review: owners' reports and price"
brand: "ps-audio"
kind: "review"
layout: "classic"
ending: "balance"
next: "index"
tier: "high"
category: "digital"
product: "PS Audio DirectStream DAC"
dek: "A converter that kept changing by download, long after it was sold."
summary: "PS Audio's DirectStream turns every signal into DSD with hand-written code, and free updates changed its sound for years. What the measurements show, why reviews need a date, and what to ask of a used one."
date: "2026-09-04"
updated: "2026-12-23"
readMinutes: 9
price: "$5,995 / US, Stereophile, 2014"
priceUsd: 5995
specs: [["Conversion", "DSD on a programmable chip"], ["Inputs", "PCM to 352.8 kHz, DSD64 and DSD128"], ["Output", "2.81 V or 1.41 V, balanced"], ["Response", "20 Hz to 20 kHz, ±0.25 dB"], ["Dimensions", "17 × 4 × 14 in"], ["Status", "replaced by the MK2 in 2023"]]
specSource: "Figures from PS Audio, as printed in Stereophile, 2014. For official information, consult the maker."
type: "Digital-to-analogue converter"
pros: ["Detailed and three-dimensional", "Free updates changed the sound for years"]
cons: ["No gapless playback through the Bridge", "Cheap remote for the price"]
pull: "Other comparisons refuse to line up into a simple warm-to-cool scale."
sources: [{"label": "PS Audio: DirectStream DAC MK2 manual (PDF)", "url": "https://www.psaudio.com/cdn/shop/files/DirectStream_DAC_MK2_Owners_Manual_Rev_E.pdf?v=9789988248846969605"}, {"label": "Stereophile: DirectStream measurements", "url": "https://stereophile.com/content/ps-audio-perfectwave-directstream-da-processor-measurements"}, {"label": "The Absolute Sound: DirectStream announced", "url": "https://test.theabsolutesound.com/articles/ps-audio-announces-directstream-dac/"}, {"label": "Secrets of Home Theater and High Fidelity: DirectStream review", "url": "https://hometheaterhifi.com/reviews/dac/ps-audio-perfectwave-directstream-dac-review/"}, {"label": "Audiogon: Eversolo T8 into a DirectStream", "url": "https://forum.audiogon.com/discussions/eversolo-t8-i2s-into-ps-directstream-mk1-information-de-emphasis"}, {"label": "Aktives Hören (Germany): DirectStream", "url": "https://www.aktives-hoeren.de/viewtopic.php?p=87686&sid=b7ca3699f8948aa9f8c1604b2f9d28f5#p87686"}, {"label": "AudioKarma: analogue tape and digital recording", "url": "https://audiokarma.org/forums/threads/embarking-on-an-adventure-to-use-analog-media-for-digital-recording-and-playback.897302/page-3"}, {"label": "Head-Fi: DirectStream DSD DAC", "url": "https://www.head-fi.org/threads/ps-audio-direct-stream-dsd-dac.707568/page-17"}, {"label": "Hi-Fi+: July 2015 issue", "url": "https://archive.org/stream/Hi-Fi_Plus_July_2015_UK/Hi-Fi_Plus_July_2015_UK_djvu.txt"}, {"label": "TMR Audio: DirectStream DAC MK2", "url": "https://tmraudio.com/products/ps-audio-directstream-dac-mk2"}, {"label": "Stereophile: PS Audio PerfectWave DirectStream review", "url": "https://www.stereophile.com/content/ps-audio-perfectwave-directstream-da-processor"}]
image: {"src": "../../assets/photos/melt-ps-audio-directstream-front.webp", "alt": "The original DirectStream in silver under a gloss black top, with a colour touch screen at the right of the front panel", "fit": "contain", "tone": "studio", "credit": "stereophile.com"}
thumb: {"src": "../../assets/photos/melt-ps-audio-directstream-front.webp", "alt": "The original DirectStream in silver under a gloss black top, with a colour touch screen at the right of the front panel", "fit": "cover", "tone": "graphite"}
pen: "The Bench"
---

The PS Audio DirectStream DAC is an unfinished product.

It was left that way on purpose. The hardware that appeared in 2014 at $5,995, for a listener who wanted a converter that could be improved without being replaced, replacing the PerfectWave DAC, was built so that its behaviour could be rewritten after it had left the factory, with new firmware offered free. It stayed in the catalogue until 2022. The component that matters most is the code Ted Smith wrote by hand; the enclosure is where that code lives. Any opinion of the DirectStream therefore carries a date, because a judgement formed under one version of the firmware may describe a machine that another owner, running a later one, would only partly recognise.

## Code Where the Chip Should Be

There is no off-the-shelf DAC chip inside. A conventional converter begins with a part from a semiconductor house, its filters and internal arithmetic largely decided before the audio designer touches it. Smith used a field-programmable gate array instead, a blank grid of logic that becomes whatever its instructions describe.

Every signal that arrives, PCM or DSD, is first upsampled to ten times the standard DSD rate, or 28.224 MHz. It then proceeds as double-rate DSD at 5.6448 MHz. A CD rip, a high-resolution PCM file and a DSD transfer all reach the output stage in the same one-bit form.

Smith's reasons are practical. DSD can be turned into an analogue signal with little more than a low-pass filter. The format is inherently linear in conversion. When overdriven it clips softly, in the manner of tape, and a single bit in error carries no more weight than any other, so the damage stays small. A multibit PCM word offers no such equality, since a fault in its most significant bit is a large event. By converting everything to DSD, the design sidesteps the linearity and filtering problems of conventional PCM chips and takes on the filtering itself.

The bargain cuts both ways. The upsampling and volume control are authored in-house, so they can be revised, and there is no chip supplier to blame if they disappoint. The original's digital processing was rated at better than 146 dB signal-to-noise. That figure describes arithmetic inside the logic and should not be read as the noise floor at the output sockets. The calculations have room to spare. What the analogue side makes of them is a separate matter.

## The One Fixed Part

Downstream of the logic sit high-speed, high-current symmetrical video amplifiers. These drive a passive, wideband audio transformer with two jobs. It performs the low-pass filtering that turns a dense stream of single bits into a continuous waveform, and it provides galvanic isolation, so that no direct conductive path joins the converter's internal circuitry to the output.

Firmware can change the numbers sent to this stage. It cannot change the windings. Whatever the code learns, its results must still pass through the same transformer, which works as the fixer in a darkroom does: it holds the image that the earlier chemistry produced.

Timing is handled with similar economy. A single master clock governs the machine. Incoming data is read by a proprietary method of sampling and recognition, in place of classic edge detection, and the result is described as largely immune to incoming jitter. The word "largely" is worth keeping. It suggests that the choice of source should matter less than usual, while leaving room for it to matter.

Users' experience is encouraging here. One tester praised the result of feeding a Logitech Transporter into the balanced AES/EBU input. A reviewer had good results from an OPPO UDP-203 on the coaxial socket and a Mac mini over USB. None of this proves the inputs sound identical, but it does suggest that a new owner need not replace a decent source on the first day.

The test bench is less forgiving. Stereophile measured second-harmonic distortion of 0.014% and third-harmonic distortion of 0.029% at 1 kHz. At 50 Hz the second harmonic rose to 0.7%, fifty times the 1 kHz figure. With 24-bit data, resolution reached only about 17 bits. A transformer asked to pass low frequencies is a plausible place to look for the rise in bass distortion, though that is an inference, and the figures alone do not assign blame.

<!-- cut -->

Response was less contentious. The official specification is 20 Hz to 20 kHz within ±0.25 dB. The measurements showed a slight bass rolloff, down 0.8 dB at 10 Hz, and a gentle decline above 50 kHz with 192 kHz sampling. Both sit outside the specified band.

Output impedance is the figure a system builder should copy into a notebook. PS Audio quotes under 100 Ω balanced and under 200 Ω single-ended. Stereophile found 296 Ω balanced and 124 Ω single-ended at low and middle frequencies. The balanced result is nearly three times the official ceiling. Into an amplifier with a 10 kΩ input it would cost about a quarter of a decibel, which is manageable. An unusually low input impedance deserves a second look.

This matters because PS Audio strongly recommends using the variable outputs to drive power amplifiers directly, and prefers the balanced XLR connection. The original delivers 2.818 V RMS from its balanced outputs on the high setting, 6 dB above the 1.414 V single-ended figure. The volume control is digital and described as lossless, so the converter can stand in for a preamplifier, and one reviewer ran it straight into monoblock power amplifiers. An owner with no analogue sources can remove a box and a pair of interconnects from the chain. The converter's own character then reaches the amplifier with no preamplifier to colour or disguise it.

The manufacturer's wider prescription includes its PerfectWave AC cords, a P12, P15 or P20 Power Plant, and its PerfectWave SACD Transport connected over I²S. These are the house pairings, and should be read as such.

![The rear of the original DirectStream: balanced and single-ended outputs, six digital inputs and a slot for the network card](../../assets/photos/fade-ps-audio-directstream-rear.webp)

*The rear of the original, with two I²S sockets and the slot for the Bridge. Photo: stereophile.com.*

## A Sound With Versions

Ask what the DirectStream sounds like and the accurate reply is another question: which firmware? One user heard the earlier releases as warm and laid back, and the release called Redcloud as more neutral and meatier, with less of a tilt toward comfort and more body in the notes. The hardware on the rack had not changed. Its account of the same recording had.

Beside the Aqua La Scala MKII and the AURALiC Vega, the DirectStream struck one reviewer as the more mellow and understated of the company. Stereophile's reviewer heard something related, a slight rounding-off of the sound, and suspected that the limited resolution and poor low-frequency linearity contributed to it. The suspicion is reasonable and remains a suspicion. Second-harmonic distortion that climbs in the bass could plausibly thicken a plucked double bass, adding an octave's shadow to its lowest notes, but a measurement at one frequency cannot settle what an ear will make of it.

Against an older disc player, the verdict was sharper. An owner of the Wadia 861 SE found the PS Audio more three-dimensional, more detailed and fresher. The Wadia could still score on voices, yet was clearly beaten overall. It is a useful pair of findings: the gain lies in depth and information, while on a singer's tone the older machine kept an argument.

Other comparisons refuse to line up into a simple warm-to-cool scale. Listeners weighing it against the Chord DAVE and the Denafrips Terminator have noted that the DirectStream is not as warm as some expect, and that the Terminator is darker, with emphasised bass. One reviewer called it the first real rival to the DSD converters of Playback Designs. Stereophile's recommended components list placed it alongside the T+A DAC8 DSD.

These judgements carry no common firmware stamp. A mellow verdict and a not-so-warm verdict may reflect different ears, different systems or different code. Probably some of each. The same caution applies to the measurements, which describe particular hardware running particular instructions on a particular day.

Time adds another variable. One tester heard an initial edginess that disappeared after three to four days, with improvement continuing over about 100 hours. A prudent buyer lets the unit run that long before forming an opinion, and before trading cables to cure a fault that may leave on its own.

An unfinished object also has loose ends, and several are plainly practical. One user reported pops when switching between PCM and DSD, so it is sensible to lower the volume before jumping between formats, above all when the DAC drives the power amplifiers directly.

The I²S inputs use an HDMI-style connection in a proprietary arrangement: it serves compatible audio components and will not work with other HDMI equipment. Some streamers speak it. On the Eversolo T8 and T10, output modes 7 and 8 match the PS Audio standard. On one T8, mode 7 set a de-emphasis flag, which if acted upon would trim the treble of a recording that never asked for it. Mode 8 avoided the flag. Start there.

The original's optional Bridge II network card can bring Spotify, Tidal and Qobuz into the chassis. One owner's complaint about the Bridge will matter to anyone who plays live albums or continuous works: no gapless playback. The Mcontrol app works, though a reviewer found it clumsy. Another tester called the remote cheap, and an outrage on a component listed at €6,500. The same critic missed a BNC S/PDIF socket and wondered who needed two I²S inputs.

Firmware can address behaviour. It cannot make a handset feel expensive or grow a new connector.

![The DirectStream DAC MK2 in silver, with a narrow display and a round control pad in place of the touch screen](../../assets/photos/cut-ps-audio-directstream-mk2-silver.webp)

*The MK2, which gave up the touch screen for a narrow display and a round control pad. Photo: PS Audio.*

## What Code Could Not Supply

The DirectStream DAC MK2 arrived in January 2023 at $7,999, with changes that no download could have delivered.

Two FPGAs replace the single array of the original. The upsampling rate doubles to twenty times standard DSD, 56.448 MHz, and the conversion rate doubles with it to quad-rate DSD at 11.2896 MHz. Every digital input and output is galvanically isolated. The volume control is 20 bits wide within a 50-bit datapath and offers six attenuation levels. Rated digital processing signal-to-noise rises above 210 dB for upsampling and above 330 dB for the volume control and modulator. I²S and USB now accept PCM up to 705.6 kHz and DSD256; the original stopped at 352.8 kHz and DSD128.

Output rises to 4 V RMS balanced and 2 V single-ended. The balanced figure is about 3 dB above the original's, so any comparison between the two needs careful level matching, or the newer unit will collect an advantage it has not earned. A second balanced XLR input appears. There is no Ethernet port, and an owner who streams must bring an external source.

One number moves in a direction that a brochure would not choose. Official distortion at 1 kHz full scale is under 0.1%, where the original was specified under 0.03%. A published ceiling says little about a typical unit, and the bench figures quoted earlier should not be assumed to carry over to the new machine. Much of the MK2's advance is documented in the digital domain. What reaches the loudspeaker still has to be judged at the analogue sockets.

The original, meanwhile, is now a second-hand proposition: 22 lb, in a case 14 by 17 by 4 inches, rated at 30 W. A prospective buyer should ask which firmware it is running before asking anything about the finish. The next question is whether a mellow converter with a sense of depth and a measured weakness in the bass suits the rest of the system. A lean amplifier and loudspeaker may welcome its rounding. A system already soft at the edges may want a firmer hand.

Discontinuation ended the manufacture of a chassis, and the chassis was never the whole of the thing. A converter like this is complete only when its last new line of code has been loaded. No announcement need mark the day. An owner will recognise it slowly, by the fact that nothing comes after, and will then be left with what every other DAC offers from the start: a sound that has stopped changing, and the question of whether to live with it.
