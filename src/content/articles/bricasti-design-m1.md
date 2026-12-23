---
title: "Bricasti Removed Nearly Everything, Then Offered Fifteen Filters"
seoTitle: "Bricasti Design M1 review: owners' reports and price"
brand: "bricasti-design"
kind: "review"
layout: "split"
ending: "checklist"
next: "feature"
tier: "high"
category: "digital"
product: "Bricasti Design M1"
dek: "A converter that began with nearly nothing on it and grew fifteen filters."
summary: "The first Bricasti M1 had no volume control, no headphone jack and no remote. It performed no sample-rate conversion, and said so with some pride."
date: "2026-04-02"
updated: "2026-12-23"
readMinutes: 9
price: "$7,995 / Stereophile"
priceUsd: 7995
type: "Reference DAC"
pros: ["Large gains in stage and timbre for one listener", "Fast, open and revealing"]
cons: ["Filter choice divides everyone", "Useful extras are paid upgrades"]
pull: "A volume control is a part, and so is a headphone amplifier."
sources: [{"label": "bricasti.com", "url": "https://www.bricasti.com/en/consumer/m1.php"}, {"label": "bricasti.com: vumetre6 Bricasti", "url": "https://www.bricasti.com/reviews/vumetre6_Bricasti.pdf"}, {"label": "bricasti.com: stereophile review", "url": "https://www.bricasti.com/images/stereophile_review.pdf"}, {"label": "Stereophile: bricasti design m1 da converter", "url": "https://stereophile.com/content/bricasti-design-m1-da-converter"}, {"label": "The Absolute Sound", "url": "https://test.theabsolutesound.com/tag/bricasti/"}, {"label": "Hi-Fi News: bricasti design m1 6500", "url": "https://www.hifinews.com/content/bricasti-design-m1-%C2%A36500"}, {"label": "Audiogon: bricasti happiness", "url": "https://forum.audiogon.com/discussions/bricasti-happiness"}, {"label": "Audiogon: bricasti m1 da converters", "url": "https://www.audiogon.com/listings/lisb9d6j-bricasti-m1-da-converters"}, {"label": "What's Best Forum: bricasti design ltd dac", "url": "https://www.whatsbestforum.com/threads/bricasti-design-ltd-dac.4155/#post-244192"}, {"label": "Head-Fi: bricasti m1 versions upgrades and impressions 2011 2018", "url": "https://www.head-fi.org/threads/bricasti-m1-versions-upgrades-and-impressions-2011-2018.879983/"}, {"label": "bricasti.jp: m1SE dac jp v132 editorial 20170807", "url": "https://www.bricasti.jp/wp-content/uploads/2017/08/m1SE_dac_jp_v132_editorial_20170807.pdf"}, {"label": "bricasti.it: bricasti m1 classic", "url": "https://www.bricasti.it/bricasti-m1-classic/"}]
image: {"src": "../../assets/photos/fade-bricasti-design-m1-1.webp", "alt": "A later version of the M1, with blue-lettered display and silver volume knob. Some of what was left out eventually came back.", "fit": "cover", "tone": "graphite", "credit": "bricasti.it"}
thumb: {"src": "../../assets/photos/fade-bricasti-design-m1-1.webp", "alt": "A later version of the M1, with blue-lettered display and silver volume knob. Some of what was left out eventually came back.", "fit": "cover", "tone": "graphite"}
pen: "The Column"
---

The first Bricasti M1 had no volume control, no headphone jack and no remote. It performed no sample-rate conversion, and said so with some pride. What it did have was seven ways of turning the same disc back into music.

Seven later became fifteen, and the experienced listeners who have worked through them cannot agree on which to use. John Atkinson of *Stereophile* settled on one, his colleague John Marks on another, *Hi-Fi News* on a third. Owners have since added choices of their own, and at least one changed his mind after altering something with no obvious connection to digital filtering at all.

## The Parts List, Shortened

The M1 appeared around 2010 as Bricasti's first converter for domestic buyers, following a professional reverb, the M7. The company's co-founders had come from Lexicon and Harman. Hardware engineering was contracted to AeVee Labs, founded by a former chief engineer at Madrigal, so the pedigree joined the recording studio to specialist hi-fi before a single board was laid out.

The price was £6,500 in *Hi-Fi News* in 2011 and $7,995 in *Stereophile* in 2012. For that money the buyer received a converter and very little else.

The brief called for a sound that was "fast," "revealing," "open" and "spacious." The method was deletion. "Get rid of all that other stuff" is the company's own summary, though a second remark is more useful: "the sound is only as good as the sound of the worst component part."

Taken seriously, that sentence is a design rule. A volume control is a part, and so is a headphone amplifier. A remote receiver needs power and a ground reference; a sample-rate converter needs both, along with processing of its own. Each addition complicates the supply and grounding scheme, so Bricasti left them out and spent the effort elsewhere.

Much of that effort went into Red Book. The company cites two years of development on the inherent problems of CD playback, using its own solutions in place of off-the-shelf ones. For anyone with a wall of silver discs, it was the right place to look.

The original digital board shows where the work was done. An Analog Devices ADSP-21368 SHARC processor, working with a Xilinx FPGA and an ADSP-BF532 Blackfin, handled S/PDIF reception, front-panel control, clock synchronization and Bricasti's own oversampled reconstruction filters. The converter chip's internal digital volume control was bypassed. Even inside the silicon, something had been left out.

The subtraction has not remained absolute. Later versions added USB, the remote became standard, and a network player card joined the options.

## Two of Everything, Six Compartments

What the deletions paid for was duplication.

Each channel has its own linear power supply, with a toroidal transformer and active transistor regulation. Each has its own Analog Devices AD1955, a stereo converter chip used here in differential mono mode to increase dynamic range. Each has its own Direct Digital Synthesis clock, placed millimeters from the converter it serves, and its own analog output circuit.

The digital processing sits on a separate central board with a third dedicated supply. Six internal boards occupy compartments milled into the top and bottom plates of a solid aluminum chassis, anodized and laser-etched. The analog boards are made of Arlon, a ceramic-filled PTFE material, and laid out as mirror images.

The output stage uses four AD843 op-amps, a part with a 250 V/µs slew rate, followed by discrete-transistor buffers; Bricasti claims 200 V/µs ahead of the buffer. Balanced and single-ended outputs are separately buffered, and isolated from each other.

Jitter was the problem the designers put first, and those short clock paths were their answer. The specification is 8 picoseconds at 48 kHz and 6 at 96 kHz. *Stereophile*'s measurements agreed with both. Channel separation measured better than 125 dB below 1 kHz and still 113 dB at the top of the audioband, which is the sort of result that two supplies and two sets of analog boards exist to produce.

<!-- cut -->

The rest of the official sheet is orderly. Dynamic range exceeds 120 dB, A-weighted. THD+N at 1 kHz is 0.0006% at full scale and 0.0004% at −30 dBFS. Response at a 44.1 kHz sample rate is 10 Hz to 20 kHz, within +0 and −0.2 dB, but that last figure deserves a footnote, because the filter in use matters. *Stereophile* found that Filter 1 rolled off sharply just below 20 kHz at that rate. At 96 and 192 kHz the magazine measured −3 dB points of 33 and 55 kHz.

Output impedance is quoted as 40 ohms for both outputs, where *Stereophile* measured 58 ohms balanced and 29 single-ended. Neither pair of numbers should trouble a sensibly designed preamplifier.

The outside of the box is less settled than its clocks. Published heights range from about 63 mm to 114 mm, and weights from 5.4 to 6.8 kg. Measure the shelf, and be generous.

![Black front, silver top cover, three vent grilles. The openings have work to do.](../../assets/photos/fade-bricasti-design-m1-2.webp)

*Black front, silver top cover, three vent grilles. The openings have work to do. Photo: Bricasti Design.*

Generous, because the M1 runs hot. Power consumption is a modest 28 watts, yet *Stereophile* recorded 39°C on the top panel after a day of operation. The specified ambient range stops at 40°C, the Japanese manual warns against poorly ventilated racks, and thermal protection will stop playback if the advice is ignored. *Hi-Fi News* disliked the large ventilation slots in the cover. An owner who stacks a preamplifier on top of them will soon learn what they were for.

## The One Question Left Open

Everything described so far is fixed. Nobody can move a clock or rewire a supply from the front panel. What the owner can change is the filter.

The original seven grew to nine linear-phase and six minimum-phase options, and Series II added three more for DSD. A linear-phase filter rings symmetrically, before and after a transient; a minimum-phase filter moves the ringing behind it, where the note itself may help to hide it. Cutoff and slope vary the result further. These are real differences in how the converter reconstructs a signal, and Bricasti declines to pick a winner.

Others have picked. Atkinson preferred Filter 6, and felt that Filter 4 smoothed over fine detail. Marks preferred Filter 4. *Hi-Fi News* chose Filter 1, and one owner Filter 2. Filter 0 drew a plain verdict at *Stereophile*: flat and uninvolving. Another owner used Minimum Phase 2 for Red Book and Minimum Phase 4 for some high-resolution material, treating the menu as a set of tools for different recordings.

The oddest case is the owner who replaced the power supply and fitted Hi-Fi Tuning Supreme fuses. A slight edge in the treble went away, and his preferred filter moved from Minimum Phase 2 to Minimum Phase 0. Two items changed at once in one system cannot tell us which was responsible, or why. The practical lesson survives the uncertainty: a filter preference describes a whole system on a particular day. Choose again after changing anything upstream or down.

Cables can muddy the choice too. A Head-Fi owner drove Stax 009 headphones through a KGSSHV Carbon amplifier and a pair of LCD-4s through a Violectric V281. With the LCD-4s he first heard slight shoutiness and thinned mid-bass, faults easily blamed on a converter. The cause turned out to be silver-plated Nordost Purple Flare interconnects. Standard Mogami sounded neutral, and he preferred it. A Head-Fi listener arriving from a Yggdrasil and an Auralic Vega reported large gains in soundstage, imaging and timbre, most clearly on the Stax.

The M1 has kept varied company. *Stereophile* fed its BNC input from an Empirical Audio Off-Ramp4 USB converter and its AES/EBU input from an Ayre C-5xe player. An owner running an Aurender N20 into a Series II, over DH Labs Silver Reference AES/EBU cable, found streaming equal to local files or better. In France it has been heard with an Audio Note Conqueror valve amplifier and Tannoy Cheviots, and with a Hegel H360 and ProAc Response D2s.

Against named converters, Atkinson's notes are specific. Beside the Weiss DAC202 and the dCS Debussy, the Bricasti sounded slightly warmer, with a more transparent soundstage, and its bass was clearer than the Weiss's. He called it a worthy successor to the Mark Levinson No.30.6 as New England's stakeholder among the leading D/A processors. The separate supplies and boards are a plausible source of that spatial openness. Plausible is as far as the evidence goes.

A French reviewer set it against the Nagra Dil and found both neutral in the professional manner, with the Bricasti about a decade more recent in design and striking in its resolution. An owner comparing an M1 mkII with Bricasti's own M3 judged them 85 percent alike and tonally identical. The M1 had the deeper, wider stage and more room between instruments, which is what one hopes two of everything will buy.

Deletion also moves some costs onto the owner. Without a volume control, an original M1 needs a preamplifier, even in an all-digital system, and one forum member complained that this doubled the expense. The balanced output can at least be set anywhere from 1.95 to 9.75 volts, with a default of 3.9, so matching levels over XLR is easy. The RCA output is fixed at a specified 2 volts. One owner put it at only 1.2 and found it marginal for driving low-gain First Watt SIT-5 monoblocks into less efficient speakers. Anyone planning to run single-ended into such an amplifier should do the gain arithmetic with the lower figure.

## What Came Back

A design built by omission invites a simple test: which of the missing things did people actually miss?

USB, first. *Hi-Fi News* placed the M1 clearly in the same league as the dCS Debussy at a lower price, and named an asynchronous USB input as the one thing it lacked. The early M1 also limited Toslink to 96 kHz and offered no two-wire connection above that rate.

Bricasti has since filled most of the gaps. USB arrived, eventually taking PCM to 384 kHz and DSD to DSD256. The MDx processor, from March 2020, replaced the original digital processing, added native DSD256 and improved master clock synchronization. The Special Edition brought Stillpoints feet, point-to-point wiring and larger power capacitors. The Limited Gold paired the same feet with 40-micron gold plating.

![Display, rotary knob and standby button, with a red LED showing through the side vents. The exterior says little about which upgrades are inside.](../../assets/photos/fade-bricasti-design-m1-3.webp)

*Display, rotary knob and standby button, with a red LED showing through the side vents. The exterior says little about which upgrades are inside. Photo: Bricasti Design.*

Few converters are still being upgraded after fifteen years, and that is welcome. The price of keeping up is less tidy. MDx has been listed at $1,250, Series II at $2,500 and SE at $1,000, so a used buyer must establish exactly what is installed before comparing one M1 with another. One forum member's advice is to sell the old unit and buy a new Series II. Whether that makes sense depends on what the old one fetches.

The network card adds Ethernet and DLNA. One owner finds its streaming interface, using JPlay, janky beside what Lumin offers. This is the least surprising criticism in the M1's history: a company that began by throwing features out was never likely to be at its most fluent when putting them back.

The harder criticisms concern the sound. One listener found that the M1 bettered everything in a long comparison except the Playback Designs MPD-3, and that machine brought hiss and hum with it. A professional user was less persuaded. Against the Playback Designs MPS-5 and the Digital Audio Denmark AX24, he heard slightly exaggerated bass from the Bricasti, and above 120 Hz, through the middle and upper registers, he preferred the other two.

The sharpest dissent comes from an Audiogon audition with ATC 100 speakers and Mark Levinson amplification. The M1 was judged technically excellent. Beside the MPS-5, though, it seemed less lifelike, its soundstage contrived, its character that of a souped-up DAC1.

That listener and Atkinson were describing the same quality of space, one hearing a window and the other a stage set. Bricasti could shorten the clock paths, divide the supplies and wall off the boards, because a picosecond is a picosecond in any room. What remained after all that subtraction was a matter of taste, and the company had the good sense to put it on a menu. The fifteen filters are where its certainty ran out, and where the owner's work begins.
