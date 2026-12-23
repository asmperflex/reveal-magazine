---
title: "Ten Op-Amps and a Question of Valves"
seoTitle: "Accustic Arts Tube DAC II review: owners' reports and price"
brand: "accustic-arts"
kind: "review"
layout: "ledger"
ending: "columns"
next: "index"
tier: "high"
category: "digital"
product: "Accustic Arts Tube DAC II"
dek: "A German converter with valves at the output, op-amps before them and a question about which you hear."
summary: "The Accustic Arts Tube DAC II has a 12AX7 in its analogue stage. It has Burr Brown OPA627 op-amps ahead of that valve and more of them behind it, ten in all."
date: "2026-07-15"
updated: "2026-12-23"
readMinutes: 9
price: "€6,390"
type: "Reference DAC"
pros: ["Wide, open soundstage", "Solid build with brass details"]
cons: ["Some edge lost in the upper partials", "Benefits of the valves are debated"]
pull: "With German Physiks PQS-302 floorstanders, one reviewer noted a wide, open soundstage."
sources: [{"label": "accusticarts.de: tube dac ii details de", "url": "http://www.accusticarts.de/pdf/zeichnungen/tube-dac-ii-details-de.pdf"}, {"label": "accusticarts.de: Drive II DAC II", "url": "https://www.accusticarts.de/wp-content/uploads/Drive-II-DAC-II.pdf"}, {"label": "accusticarts.de", "url": "http://www.accusticarts.de/pdf/testberichte/2008-01-hifirecords.pdf"}, {"label": "Hi-Fi News: accustic arts drive iitube dac ii 67506150", "url": "https://www.hifinews.com/content/accustic-arts-drive-iitube-dac-ii-%C2%A36750%C2%A36150?qt-related_posts=2#qt-related_posts"}, {"label": "High Fidelity (Poland)", "url": "https://highfidelity.pl/@main-1557&lang="}, {"label": "6moons", "url": "https://6moons.com/audioreviews2/accusticarts3/2.html"}, {"label": "Audiogon: dodson 218 vs accustic arts tube dac ii", "url": "https://forum.audiogon.com/discussions/dodson-218-vs-accustic-arts-tube-dac-ii?highlight=accustic%2Barts"}, {"label": "Hifisentralen (Norway): accustic arts reference series", "url": "https://www.hifisentralen.no/forumet/threads/accustic-arts-reference-series.12993/#post-276735"}, {"label": "Audio Science Review", "url": "https://www.audiosciencereview.com/forum/index.php?threads/870-digital-sources-from-1992-to-2025-ranked-by-thd.47789/#post-1712071"}, {"label": "What's Best Forum: gryphon audio kalliope dac", "url": "https://www.whatsbestforum.com/threads/gryphon-audio-kalliope-dac.10542/page-2"}, {"label": "techradar.com: accustic arts tube dac ii 239180", "url": "https://www.techradar.com/reviews/audio-visual/hi-fi-and-audio/audio-systems/accustic-arts-tube-dac-ii-239180/review"}, {"label": "SoundStage!: 57 accustic arts reference tube dac ii se digital to analog converter and", "url": "https://www.ultra.soundstagenetwork.com/index.php/equipment-menu/57-accustic-arts-reference-tube-dac-ii-se-digital-to-analog-converter-and-reference-drive-ii-cd-transport"}]
image: {"src": "../../assets/photos/fade-accustic-arts-tube-dac-ii-1.webp", "alt": "Silver fascia, two chrome-capped knobs and a perforated lid carrying the logo: the outside of the argument.", "fit": "cover", "tone": "graphite", "credit": "Accustic Arts"}
thumb: {"src": "../../assets/photos/fade-accustic-arts-tube-dac-ii-1.webp", "alt": "Silver fascia, two chrome-capped knobs and a perforated lid carrying the logo: the outside of the argument.", "fit": "cover", "tone": "graphite"}
pen: "Crossfire"
---

The Accustic Arts Tube DAC II has a 12AX7 in its analogue stage. It has Burr Brown OPA627 op-amps ahead of that valve and more of them behind it, ten in all. An engineer is obliged to ask what the valve is for.

The signal path offers some clues. After conversion, the signal meets a GIC filter, or Generalised Impedance Converter, an active network whose job is to remove what the conversion process leaves above the audio band. Next comes a transistor stage built on the OPA627, and then the valve, a selected 12AX7 or 7025. A balancing section, again using OPA627s, completes a fully balanced output stage run in pure Class A, with both XLR and RCA sockets.

What can each plausibly be responsible for? The filter shapes the top octave and decides how much survives beyond it. The first op-amp stage can present that filter with a predictable load and set the level and impedance the valve sees. The balancing section creates the two phases and drives the cable. That leaves the valve in the middle, neither filtering nor facing the outside world. It may contribute gain, or a particular distribution of harmonics, or both. Accustic Arts describes its tube-hybrid arrangement as combining very high impedance, very high bandwidth, very low distortion and a good-natured distortion spectrum. The last item is the interesting one. A good-natured spectrum is still a spectrum.

A note on counting: "the valve" here means the valve stage. The maker speaks of its tubes in the plural, and the chassis has two windows through which to look for them.

## Twenty-Six Multipliers, One Mean

The valve gets the attention, but the digital section does far more arithmetic.

A dedicated receiver accepts PCM at 32, 44.1 or 48 kHz, with input switching handled by a contactless controller. Behind it sits a 32-bit microcomputer in dual-mono configuration. This contains a high-precision crystal oscillator, a 32-bit digital filter with de-emphasis, and 26 parallel 32-bit multiplier processors performing eight-times oversampling. The processed data then goes to two separate D/A converter chips, one per channel.

The stated reasoning is specific. Accustic Arts wished to avoid the high-frequency noise penalty it associates with conventional upsampling, so it chose to oversample eight times, let the 26 multipliers compute, and take a mean. The claimed result is true 32-bit resolution, lower noise and no need for aggressive filtering.

Some care is needed here. Twenty-six identical calculations on identical data would return 26 identical answers, and their mean would be the first one again. For averaging to remove anything, the processors' contributions must differ in some useful way. Nor does 32-bit arithmetic put 32 bits of information on a compact disc, which was issued with 16. Long word length in the filter is still worth having, since it keeps rounding errors far below the source. That is a narrower statement, and a safer one.

The dual-mono arrangement is easier to follow. Left and right are processed in parallel and converted in separate chips, with the stated aim of preserving simultaneous timing between channels. Where a listener reports firm image placement, this is one candidate cause among several.

The filter has drawn a more pointed objection. One reviewer judged it standard and slightly short of optimal, with too little attenuation above 20 kHz and a small degree of aliasing as a consequence. A stickler would call those products images, since they arise on the replay side, but the complaint survives the change of noun. A gentle filter leaves some ultrasonic residue for the GIC stage, the valve and the following amplifier to deal with. "No need for aggressive filtering" is a design choice. It has a cost, and this is probably where it is paid.

A professional reviewer also heard a very slight hardness in the highest registers, on instruments with extended harmonics such as the violin. That places the fault in the upper partials, where bowed strings carry their edge, and not in the body of the note. It would be tidy to blame the filter. Tidiness is not evidence, though, and the two observations may be no more than neighbours.

<!-- cut -->

## Four Supplies for Thirty Watts

The later MK3 version is rated to consume 30 W at most. The power arrangement behind this family of converters would not embarrass something much hungrier.

Two magnetically shielded toroidal transformers divide the work, 100 VA for the digital side and 50 VA for the tubes. Four supplies follow. The digital processing has a high-precision supply with exact voltage stabilisation, and the analogue output stage has its own, with several regulators in cascade. The tube section gets a high-voltage supply, while the heaters are fed separately. Total capacitance is about 84,000 µF.

The thinking is conventional and sound. Digital circuits draw current in sharp bursts, which should be kept off analogue rails. Cascaded regulators each reduce what the previous one let through. Heaters draw steady and comparatively heavy current, better not shared with anything delicate. None of this tells us how the converter sounds, though it does remove several reasons for it to sound different on a bad day.

The case follows the same habit. Its side panels and front plate are aluminium, 10 mm thick, microlined and anodised in silver or black. The two German rotary switches have gold-plated silver contacts rated for at least 25,000 cycles; at ten operations a day, that is nearly seven years, and the figure is a minimum. The knobs and logo are solid brass, polished and chrome-plated. The brass does nothing for the signal, and nobody need pretend otherwise.

The original measures 100 × 482 × 375 mm, height, width and depth. The MK3 keeps those dimensions and weighs 12 kg. The tubes are selected and long-term tested, and can be replaced without adjustment.

![Black version with large chrome knobs and positions marked IN 1 to IN 5. The original has three digital inputs, so buyers should confirm which variant is in front of them.](../../assets/photos/fade-accustic-arts-tube-dac-ii-2.webp)

*Black version with large chrome knobs and positions marked IN 1 to IN 5. The original has three digital inputs, so buyers should confirm which variant is in front of them. Photo: usatubeaudio.com.*

One listening report complicates this orderly picture. A reviewer of the SE version changed to Dynamic Design power cords and found that a little midbass emphasis tightened, focus improved and both frequency extremes reached further. With this much regulation inside, one might expect the mains lead to matter little. The listener heard otherwise. It is a single observation in a single system, and a prospective owner can repeat the experiment with a borrowed cable before paying for one.

## What the Bench and the Sofa Report

The bench first. HiFi Records measured total harmonic distortion of 0.0031%. The official MK3 figure for THD plus noise is 0.003%, at 24 bits from 22 Hz to 22 kHz. The two are not identical tests, but they do not quarrel. Intermodulation comes in at 0.0037% by the SMPTE method and 0.017% by the CCIF method, which uses two closely spaced high tones and is the less flattering of the pair here.

Output voltage measured 2.147 V, a little above the customary 2 V, so in a quick comparison the Tube DAC II may enjoy a slight advantage in loudness over a source that keeps to the standard. DC offset is below 0.2 mV. Output impedance measured 39 Ω, against 33 Ω in the MK3 documentation for RCA and 2 × 33 Ω for XLR. Either way it is low, and ordinary cable runs into ordinary preamplifiers should give it no trouble. Official MK3 crosstalk is 107 dB, consistent with the care taken to keep the channels apart. Given the argument about the filter, a buyer should know that no frequency response is specified.

Now the sofa. The most searching comparison is with the dCS Purcell and Delius pairing. In DSD mode the dCS was judged slightly more analytical, while the Accustic Arts matched it in most respects for far less money. The Tube DAC II was listed at €6,390 in Germany and £6,150 in the UK.

One listener found that the same CDs sounded more analogue through the Tube DAC II than through an EMM Labs converter, with better imaging and a clearer stage. Another placed it in a different category from the Dodson DAC, and above it. Against the Simaudio Moon Evolution 750D, the SE version was called an even match with different strengths. The comparison between the MK2 and the BMC UltraDAC is more useful, because it says where the difference lay: the Accustic Arts retrieved more midrange, the BMC more treble. A listener who lives with voices and one who lives with cymbals could read that sentence and buy different boxes.

The SE also figured in a two-box test. Partnered with the Drive II, it bettered the Esoteric DV-50S and DV-60 for timbral accuracy and air, although the DV-50S had the heavier bass. The result belongs to the pair and cannot be assigned to the converter alone.

Not every list puts it near the summit. One listener who counted the MK2 among the converters he had heard gave first place to the Gryphon Kalliope and second to the Metronome C-8, with the Esoteric K-01 and dCS Vivaldi sharing third.

The systems around it matter too. Reviewers have run the DAC into Accustic Arts' own Tube Preamp II and AMP II MK2, and into McIntosh's C2200 and MC2102 with Wilson Sophia loudspeakers. With German Physiks PQS-302 floorstanders, one reviewer noted a wide, open soundstage. That is compatible with low crosstalk and a dual-mono layout. It is also compatible with the loudspeakers, which have their own views on width.

Transport matching has caused little difficulty. One owner reports a very good match with an Accustic Arts MK11, and another, using an MBL 1521A, reports excellent results. One reviewer's Drive II had a minor read-switch fault, which customer service resolved.

Poor recordings receive no assistance. A review of the MK2 found that their flaws remain in plain view, which should give pause to any buyer hoping the valve would act as a sympathetic editor. Low measured distortion and an exposed bad master are not in conflict.

## The 48 kHz Ceiling

![Silver chassis with laser-cut logo, blue indicator and two tube windows. The valves have a view out; their contribution is harder to see.](../../assets/photos/fade-accustic-arts-tube-dac-ii-3.webp)

*Silver chassis with laser-cut logo, blue indicator and two tube windows. The valves have a view out; their contribution is harder to see. Photo: techradar.com.*

The original Tube DAC II stops at 48 kHz. It has no USB input. Its three digital inputs are XLR, BNC and RCA, and it also provides digital outputs, but it does not handle SACD or DVD-A material. In practice it is a converter for Redbook CD and for other PCM sources that stay within its limits.

This was a reasonable brief for a CD-era machine, and a less convenient one beside a computer full of high-resolution files. One owner considered a move to the Berkeley Alpha DAC for exactly that reason. The temptation is easy to understand. No quantity of capacitance will accept a sample rate the receiver does not recognise.

The later versions address it. MK2 and MK3 brought higher sample rates and USB, and the MK3 accepts up to 24-bit, 192 kHz, with Toslink added as well. Anyone shopping used should establish which model is offered before discussing price. The names are close. The capabilities are not.

The SE raises a separate matter. It carries new-old-stock Russian tubes and a higher price, and one owner did not think the first justified the second. Another enthusiast has fitted NOS Amperex 12AX7s, long plate with a G getter, and suggests that others find their own tubes to roll. Since replacement needs no adjustment, the experiment is simple. Its interpretation is less so.

Which returns us to the valve. The MK3's quoted THD plus noise of 0.003% lies roughly 90 dB below the signal. If that figure describes the complete chain, whatever harmonics the valve adds are either very small or kept small by the circuit around it. At that level, audibility through distortion alone would be a bold claim.

Yet owners change tubes and care about the result. Perhaps they are hearing differences that a single distortion figure does not describe: the order of the harmonics, noise, microphony, behaviour that shifts with signal level. Perhaps one tube differs from another in gain, and a small change in level is heard as a change in quality. Perhaps knowing which tube is installed does some of the work. A proper test would match levels, hide the identity of the valve and measure more than THD at one setting.

It might also spoil the fun. The ten op-amps can explain themselves, and so can the supplies, several times over. The valve sits among them, selected, tested, warmed by one supply and energised by another, with a window cut in the lid above it. Nobody cuts a window for an op-amp. Somewhere between the circuit diagram and that opening, a component became a character, and a listener who changes it at midnight is trying to find out which of the two he has been hearing.
