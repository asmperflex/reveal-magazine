---
title: "Behind a Common Chip, Seventeen Stages of Regulation"
seoTitle: "Ideon Audio Absolute DAC review: owners' reports and price"
brand: "ideon-audio"
kind: "review"
layout: "classic"
ending: "debate"
next: "price"
tier: "high"
category: "digital"
product: "Ideon Audio Absolute DAC"
dek: "A familiar chip inside, and an unusual effort to keep it undisturbed."
summary: "Ideon's flagship converter starts from an ESS chip anyone can buy and wraps it in seventeen regulated supplies. What that does for the sound, what four years of revisions did to the price, and who should pass."
date: "2026-09-09"
updated: "2026-12-23"
readMinutes: 9
price: "$49,900 / Meta edition, US, Stereophile 2024"
priceUsd: 49900
specs: [["Converter", "ESS ES9038PRO"], ["Inputs", "USB, AES/EBU, coaxial"], ["Formats", "PCM to 32-bit/384 kHz, DSD512"], ["Output", "9 V balanced, 4.5 V single-ended"], ["Dimensions", "490 × 110 × 350 mm"], ["Weight", "24 kg"]]
specSource: "Figures from Ideon Audio for the 2024 Meta edition. For official information, consult the maker."
type: "Reference DAC"
pros: ["Full-bodied, quiet presentation", "Very elaborate power supply"]
cons: ["Fullness can be too much in some systems", "Price has risen from $34,900 to $49,900 and beyond"]
pull: "Paralleling lets uncorrelated noise average down while the wanted signal adds."
sources: [{"label": "Ideon Audio: Absolute DAC", "url": "https://ideonaudio.com/absolute-dac/"}, {"label": "Ideon Audio: design notes", "url": "https://ideonaudio.com/absolute-perfection/"}, {"label": "Ideon Audio: press reprint (PDF)", "url": "http://ideonaudio.com/images/download/REVIEWS/4-pages-v.1.1-web.pdf"}, {"label": "Hi-Fi+: Ideon coverage", "url": "https://hifiplus.com/articles/page/12/?page=9"}, {"label": "Stereophile: Baun Audio, Ideon Audio and JMF Audio, Munich 2024", "url": "https://stereophile.com/content/baun-audio-ideon-audio-and-jmf-audio"}, {"label": "The Absolute Sound: Ideon Absolute", "url": "https://www.theabsolutesound.com/articles/ideon-audio-absolute-digital-to-analog-converter/"}, {"label": "What's Best Forum: Ideon Absolute, Time and Signature V in a system", "url": "https://www.whatsbestforum.com/threads/ideon-absolute-time-and-signature-v-in-system.41538/"}, {"label": "Audiogon: Absolute Epsilon suite listing", "url": "https://www.audiogon.com/listings/lisb87fi-ideon-audio-absolute-suite-with-absolute-epsilon-dac-absolute-time-master-clock-and-a-da-converters"}, {"label": "Naim Audio Community: show reports", "url": "https://community.naimaudio.com/t/audio-show-and-audio-event-reports/42260/122"}, {"label": "Audiogon: MSB Select, dCS Vivaldi Apex and Wadax compared", "url": "https://forum.audiogon.com/discussions/2023-dac-comparison-msb-select-vs-dcs-vivaldi-apex-vs-wadax-atlantis-r/post?postid=2547669"}, {"label": "Absolute Hi End (Australia): Absolute Epsilon", "url": "http://absolutehiend.com/product/ideon-audio-absolute-epsilon-dac-australia/"}, {"label": "Audiotechnique (Hong Kong): Ideon Absolute", "url": "https://www.audiotechnique.com/single-post/ideon-audio-absolute"}]
image: {"src": "../../assets/photos/cut-ideon-absolute-angle.webp", "alt": "The Absolute DAC from the left: a pale aluminium case with its name cut into the front beside a round control and a black window", "fit": "contain", "tone": "studio", "credit": "Ideon Audio"}
thumb: {"src": "../../assets/photos/cut-ideon-absolute-angle.webp", "alt": "The Absolute DAC from the left: a pale aluminium case with its name cut into the front beside a round control and a black window", "fit": "contain", "tone": "studio"}
pen: "Portrait"
---

Take two cameras built around the same bought-in sensor. Give one of them a different lens, a different shutter, a different processor to interpret the charge once it has been collected, and a stiffer body to hold the whole arrangement still. No photographer would confuse the results. Anyone reading only the line marked "sensor" would call them the same camera, and might reasonably ask why one costs so much more.

In the Ideon Audio Absolute DAC, a $49,900 converter for listeners who already own the rest of the system, the line marked "sensor" reads ES9038PRO.

That is an awkward line for this particular company. Ideon describes its work as entirely proprietary and in-house, neither using nor relying on off-the-shelf solutions or third-party components. It has declared "war on linear and non-linear distortion and noise." Yet at the centre of its flagship sits a 32-bit, eight-channel HyperStream converter from ESS, a part with its own maker, its own model number and its own data sheet.

## The Sensor Is Not the Camera

The contradiction is smaller than it looks, though it does not vanish. The chip comes from a third party. So do the ELNA capacitors in the power supply. The defensible version of Ideon's claim is that the design surrounding those parts is its own, and that version can be examined.

Start with firmware. Ideon says it has written more than 4,000 lines of code for the ES9038PRO. Line count measures effort and says nothing about quality, but it does suggest that the chip is being run on Ideon's terms, not dropped into a supplier's suggested circuit.

The implementation is fully differential and parallel. Differential operation carries the signal as two opposed halves, so that interference common to both can be rejected. Paralleling lets uncorrelated noise average down while the wanted signal adds. Neither technique is Ideon's invention, and both cost parts, board area and supply current.

The USB input, called USBCore, combines software-driven signal optimisation with femtosecond-class re-clocking, quoted at a phase noise below -160 dBc/Hz. It has a multi-stage linear supply of its own, with noise under 5 µV.

Three femtosecond clocks keep time, each on a dedicated power line. The reasoning is sound: a clock that shares its supply with busy circuitry can pick up the disturbance, and timing error at the point of conversion becomes error in the output. Separate feeds close one such route. The control board is isolated too, again with its own supply, which keeps the business of running a display away from the business of making a waveform.

Ideon also sells the clocking argument by the box, as the Absolute Time re-clocker and the Absolute Stream server. One listener reports that the company's re-clockers bring a more expansive soundstage and greater focus. A reviewer's chain ran from an Aurender N20 streamer through an Intona Ultimate USB cable into the Absolute Time, then to the DAC, and on through Bocchino Mayflower XLR cables to a Constellation Pictor preamplifier. AudioQuest Dragon power cables and a StromTank S1000 looked after the mains.

So a DAC that re-clocks its own USB input is being offered further re-clocking upstream. Buyers may wish to price the second box before assuming the first is complete.

<!-- cut -->

## Seventeen Stages for Thirty Watts

The Absolute draws 30 W in operation and 0.5 W in standby, less than many a reading lamp of the old filament kind. To serve that modest load it carries 17 individually regulated supply stages, more than 80 ELNA Silmic II audio capacitors, and two custom, hand-made main transformers running at more than three times the necessary current.

This is where the money visibly goes. Regulation in stages keeps one circuit's demands from appearing on another's rail. The capacitors hold charge in reserve. The transformers loaf. With so little being asked of the wall socket, headroom of this order has nothing to do with raw power; it is a choice about isolation, paid for in bulk, weight and cost.

The Meta edition, which arrived in January 2024, adds three proprietary active bridges aimed at rectification noise. A conventional diode bridge switches, and switching leaves artefacts; actively controlled devices are a recognised way to reduce them. Meta also brings a revised symmetrical analogue stage and a choice of output level: high, medium, low or variable.

That analogue stage is balanced, with four output channels, two to each side of the stereo pair, and dedicated supplies for each channel. There are no capacitors in the signal path. The 80-odd Silmics therefore work for the power supply and never pass music in series, a distinction worth keeping straight when the capacitor count is quoted across a showroom counter.

The chassis is milled from a single block of aluminium, a job of 17 hours: one for every regulator, as it happens. Its stated purposes are mechanical stability and shielding. Inside, the construction is modular, so that later hardware can be fitted. For anyone contemplating a product that has already moved from original to Epsilon to Meta, that may prove the most practical feature of all.

![The rear of the Absolute: two XLR and two RCA outputs, USB, coaxial and AES inputs, and a mains inlet](../../assets/photos/cut-ideon-absolute-rear.webp)

*The rear panel, with analogue outputs at the left and digital inputs in the middle. Photo: absolutehiend.com.*

Around the back, the digital inputs are USB, AES/EBU on XLR and coaxial on RCA. PCM is accepted up to 32-bit/384 kHz. USBCore, as its name suggests, serves only one of these doors. An owner planning to feed the AES or coaxial socket should not assume that the USB figures travel with the signal.

## Exposure Latitude

Ideon's Meta specification gives a dynamic range of 147 dB (FS) and 145 dB (AFS), while its marketing elsewhere says "up to 140dB." Signal-to-noise ratio is quoted as better than 130 dB on all outputs and total harmonic distortion as below -120 dB, both A-weighted from 20 Hz to 20 kHz. Channel separation is better than 130 dB. All are the maker's own figures, and one line is absent: Ideon specifies no frequency response, so a buyer who cares about filter behaviour at the top of the band should ask for it.

At the high setting, full scale produces 9 V RMS from the XLR outputs and 4.5 V RMS from the RCAs. Output impedance is given as 15 ohms, low enough to make long interconnects and most preamplifier inputs an easy load.

One reviewer noted that the extremely low noise floor may have you reaching for the preamplifier remote to turn the gain down. The previous paragraph offers a second explanation: 9 V is a large signal. Match the output setting to the preamplifier before giving the silence all the credit.

What do listeners hear? Chiefly, density. One owner who compared the Ideon with a Lampizator Golden Gate 2 called it "incredible—very dynamic, full-sounding, with plenty of detail." The order of those adjectives is telling. Detail comes last, as something carried by the weight of the sound and not etched on top of it. Yet the same owner found that the fullness could become too much in his system, and he preferred the Lampizator Pacific.

A report from Munich High End points the same way. With JMF Audio's HQS 6002 dual-mono power amplifier and PRS preamplifier, visitors heard fabulous bass. Show rooms have walls of their own, and the amplifier had a say, but the two accounts agree on where the Absolute puts its emphasis.

The circuit offers plausible causes. A generous, finely divided supply is the obvious place to look for steadiness under a bass line and for contrast between quiet and loud. An output stage without coupling capacitors removes one familiar suspect when fine detail goes missing. These are inferences from the design, and an owner chasing less fullness would be wiser to change the partnering amplifier than to blame a regulator.

The volume control needs plainer advice. It works in the digital domain and gives up one bit of resolution for every 6 dB of attenuation. At 24 dB down, four bits have gone. Ideon itself strongly recommends a preamplifier over driving a power amplifier directly from the variable output. It is rare for a manufacturer to fit a convenience and then argue against using it, and the candour deserves to be taken at its word.

![The front of the Absolute, its display reading usb, pcm, 384.0 kHz](../../assets/photos/cut-ideon-absolute-front.webp)

*The front, with the single control that does everything. Photo: absolutehiend.com.*

Daily use has its irritations. The single front-panel knob takes learning, since one must memorise what a push does and what a turn does. One reviewer had trouble playing DSD512 files from a USB flash drive and saw DSD256 files announced as "PCM 384," faults he regarded as classic for this kind of product. A wrong label is not proof of wrong conversion. It does mean the display should not be the only witness.

Nor do published descriptions of the Absolute always agree. Native DSD is officially supported to DSD512, while some reviews cite DSD1024. The official Meta dimensions are 490 x 110 x 350 mm (W x H x D); The Absolute Sound in 2022 gave a height of 4.7 inches, nearly a centimetre more, and High Fidelity gave 130 mm. Weight is 24 kg for the Meta, 26 kg in an earlier official listing, 28 kg according to one distributor and 22 kg in The Absolute Sound's 2021 review. Revisions may account for some of this. Before clearing a shelf or signing an invoice, ask for the specification of the actual unit on offer.

## Who Should Leave It on the Shelf

The price has a history of its own. The Absolute Sound reviewed the DAC in January 2021 at $34,900. The Epsilon revision of 2022 was $47,000. Stereophile gave $49,900 for the Meta in 2024, and a show report from AXPONA 2026 puts the figure at $55,000. The Absolute sits above the Ayazi, EOS and Ion at the top of Ideon's line, and the top has been moving.

At that altitude the neighbours are formidable. One listener who owns both this and the MSB Select II said the Ideon puts out "a lot of musical energy," and enjoyed it more for sound quality. In a 2023 discussion, another enthusiast placed the Absolute, the Select II, the Lampizator Horizon and the full dCS Vivaldi stack "almost in the same league just below Wadax," calling the Ideon "robust with balanced" and the MSB "analog like." Robust is a cousin of full; the word keeps returning in different clothes. A dealer, meanwhile, is reported to have rated the Absolute "significantly better" than the MSB Reference DAC. Dealers have interests. Within Ideon's own range, a listener who auditioned both preferred the Absolute to the Ion.

Robert Harley of The Absolute Sound placed the Absolute Epsilon trio "in the upper echelon of today's best digital playback." Note the word trio. The praise belongs to three boxes, and should not be billed to the DAC alone.

At AXPONA 2026 the converter made a positive impression alongside a Grimm MU1 server, Trilogy 914 preamplifier, Trilogy 994 monoblocks and Aequo Ensium loudspeakers. Another show report, on a system using Lockwood Mini and Harbeth Monitor 30.3 XD2 speakers with Moon River 404 amplification and the Ideon DAC, Stream and Time, found it well balanced and called the company's DACs "a great revelation."

Four kinds of buyer should still hesitate.

**The Lampizator loyalist.** One such listener holds that solid-state converters like this one lack "tube magic," while granting the Absolute its detail and speed. If valve colour is the requirement, a differential array with a capacitor-free output is not an attempt to supply it.

**The owner without a preamplifier.** Four bits at 24 dB down is a poor return on an outlay of this size. Budget for a good line stage or choose otherwise.

**The owner of an already full-sounding system.** Weight added to weight can turn to stodge. Audition at home, with your own amplifier and loudspeakers, before the transfer clears.

**The price sceptic.** Some have doubted that the gains justify the cost, and one called the Epsilon step a "huge price jack." Nothing in the specification refutes them. It lists what was built: code, clocks, 17 regulated stages, two oversized transformers and a block of aluminium with most of a day's machining in it.

Which returns us to those two cameras. Nobody ever hung a sensor on a wall. What hangs there is the picture, and the picture owes its character to everything the data sheet left out: the glass, the shutter, the hand that decided how much was enough. Ideon has decided that enough, for thirty watts, is seventeen stages. The chip has no opinion on the matter. Your own ears, in your own room, with a rival machine on the next shelf, are entitled to one.
