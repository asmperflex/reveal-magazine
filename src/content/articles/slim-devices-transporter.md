---
title: "The Transporter's Two Clocks: Metal That Waits, Software That Can't"
seoTitle: "Slim Devices Transporter review: owners' reports and price"
brand: "slim-devices"
kind: "review"
layout: "ledger"
ending: "debate"
next: "price"
tier: "high"
category: "digital"
product: "Slim Devices Transporter"
dek: "A streamer built to last for decades, tied to software that was not."
summary: "The Slim Devices Transporter was built to outlast its own instructions. Its chassis was aluminum of the kind makers like to call aircraft-grade, a loose phrase that names no particular alloy but carries a clear suggestion: here is an object meant to stay in service for decades."
date: "2026-04-08"
updated: "2026-12-23"
readMinutes: 8
price: "$1,999 / 2006"
priceUsd: 1999
type: "Network Streamer"
pros: ["Fine detail and exact imaging", "Useful as a digital transport"]
cons: ["Limited to 96 kHz", "Depends on ageing software"]
pull: "Much of the disagreement the player has provoked becomes easier to follow once one asks which of the two was being judged."
sources: [{"label": "The Absolute Sound: tested logitech transporter network music player", "url": "https://www.theabsolutesound.com/articles/tested-logitech-transporter-network-music-player/"}, {"label": "Stereophile", "url": "https://www.stereophile.com/comment/335703#comment-335703"}, {"label": "Stereophile: logitech acquires slim devices", "url": "http://stereophile.com/content/logitech-acquires-slim-devices"}, {"label": "AudioKarma: slimdevices new transporter vs squeezebox", "url": "https://audiokarma.org/forums/threads/slimdevices-new-transporter-vs-squeezebox.88332/#post-924877"}, {"label": "Head-Fi: schiit happened the story of the worlds most improbable start up", "url": "https://www.head-fi.org/threads/schiit-happened-the-story-of-the-worlds-most-improbable-start-up.701900/page-4287"}, {"label": "Audiogon: logitech transporter vs squeezebox ps audio dliii", "url": "https://forum.audiogon.com/discussions/logitech-transporter-vs-squeezebox-ps-audio-dliii"}, {"label": "The Art of Sound", "url": "https://theartofsound.net/forum/archive/index.php/t-58947.html?login=1"}, {"label": "logitech.com: Logitech Transporter ENG", "url": "http://www.logitech.com/images/pdf/userguides/eng/Logitech_Transporter-ENG.pdf"}, {"label": "raw.githubusercontent.com: lms community.github.io", "url": "https://raw.githubusercontent.com/lms-community/lms-community.github.io/main/docs/players-and-controllers/transporter.md"}]
image: {"src": "../../assets/photos/fade-slim-devices-transporter-1.webp", "alt": "Clear-anodized Transporter with its large central knob, teal display and pair of VU meters; the supplied black remote lies in front.", "fit": "cover", "tone": "graphite", "credit": "theabsolutesound.com"}
thumb: {"src": "../../assets/photos/fade-slim-devices-transporter-1.webp", "alt": "Clear-anodized Transporter with its large central knob, teal display and pair of VU meters; the supplied black remote lies in front.", "fit": "cover", "tone": "graphite"}
pen: "Letter from the Forums"
---

The Slim Devices Transporter was built to outlast its own instructions. Its chassis was aluminum of the kind makers like to call aircraft-grade, a loose phrase that names no particular alloy but carries a clear suggestion: here is an object meant to stay in service for decades. Seventeen inches wide, three high, a little over twelve deep, fanless, and anodized in black or clear, it looked in September 2006 like something that would still be on the shelf when its owner's grandchildren came to clear the house.

Inside was something of another temperament. This was a network music player whose behavior lived largely in code, in an architecture its makers named SlimDSP and described as pure software. It ran on a 325 MHz, eight-way multithreaded RISC processor, assisted by a Xilinx CPLD that could be upgraded in the field, with 64Mb of high-speed RAM for working memory and 16Mb of flash to hold the program. The case asked nothing of anyone once it had been machined and finished. The contents needed somebody to go on caring what they did.

## What the Metal Promised

Announced in July 2006 and shipped that September at $1,999, the Transporter was the flagship of the Squeezebox family. Its pitch was that network playback at 24 bits and 96kHz could be had for less than two thousand dollars, in a single box able to serve as music server, converter or digital preamplifier. Behind the pitch lay a set of physical decisions that no later firmware could revise, and they remain the best reason to take the machine seriously.

Start with the power supply. Three separate linear supplies, based on a Walter Jung design, feed the positive analog rail, the negative analog rail and the digital circuitry. Three Super Regulators then serve the analog stages at +15, -15 and +5 volts, while the processor and display draw on a low-noise switch-mode supply of their own. The arrangement concedes that a computer and an analog output stage want different things from the wall socket. The part of the player that draws characters and decodes files is kept, as far as its designers could manage, from disturbing the part that handles small voltages.

The clocking follows a similar logic. Many designs ask a phase-locked loop to chase each incoming rate, or resample everything to a single one. The Transporter does neither. It carries multiple crystal oscillators to serve the four rates it handles (44.1, 48, 88.2 and 96kHz), and it re-clocks incoming digital signals to reduce jitter. A word-clock input on BNC lets it take its place in a system that keeps its own time.

Conversion falls to AKM's AK4396, a multi-bit sigma-delta part. The chip was a catalog item; the care lay in what surrounded it, and the figure given for the finished circuit is 8dB quieter than a stock AKM implementation. The signal leaves through RCA sockets at a maximum of 2V RMS, or through balanced XLRs at 3V.

A parts list cannot say how a player sounds. It can show where the money and the worry went, and here they went to timing, supply noise and the quiet of the analog stage. None of that has needed an update since.

<!-- cut -->

## The Part That Could Be Rewritten

A player defined in software need not be finished on the day it is sold. Faults can be corrected and functions added without a screwdriver, and in 2006 this must have looked like the more durable half of the bargain, the half that would keep pace while the hardware merely held still. But upgradability is a permission, not an obligation. Somebody has to write the upgrade.

Slim Devices passed to Logitech, and the Transporter was eventually discontinued. The hope its owners expressed was a modest one: that the software would go on being supported. They had never had a dedicated forum of their own, being gathered in among the larger Squeezebox population. Some felt that Logitech, having bought a company with an early and serious position in network playback, might have become a major force in streaming, and had let the chance go.

![The black version, with teal illuminated VU meters, a large knob at left and small keys marked UP, ADD, REW and PAUSE.](../../assets/photos/fade-slim-devices-transporter-2.webp)

*The black version, with teal illuminated VU meters, a large knob at left and small keys marked UP, ADD, REW and PAUSE. Photo: darko.audio.*

The ceiling, meanwhile, stayed where it had been set. Linear PCM at 16 or 24 bits, no higher than 96kHz, was generous at launch. An owner who later called the player old technology, unable to handle DSD or MQA, was correct on the facts, whatever weight one gives those formats. Nobody should buy a Transporter expecting a download to lift that limit.

Even within its range, the software could show its seams. One reviewer ran the player with a Music Vault II, a server preloaded with the SqueezeCenter program, and found setup easy. Then came occasional wireless dropouts, and only with Apple Lossless files. A Logitech technical specialist suggested that SqueezeCenter might not have been decoding those files quickly enough. That was a possibility rather than a finding, but it is an instructive one, since it places the weakness outside the chassis altogether: in a program on another box, across a radio link, where three linear supplies can do nothing to help.

## Two Machines in One Case

It makes sense to think of the Transporter as two products sharing a fascia. One is a transport, which receives files over 802.11g wireless or 100Mbps Ethernet and hands them on through TosLink, coaxial, BNC or AES/EBU. The other is a converter with an analog output stage, which accepts the same four kinds of digital input from elsewhere. Much of the disagreement the player has provoked becomes easier to follow once one asks which of the two was being judged.

As a converter, it has had distinguished support. John Atkinson concluded that feeding its data output to a Bel Canto DAC was overkill, since the Transporter's own converters and analog circuitry were in the same league as the DAC3's. In another system it moved well ahead of every rival source, the DAC3 included, when playing 96/24 files. The Bel Canto was on that occasion playing versions downsampled to 44.1kHz, however, so the result credits the file and the player together and cannot separate them.

Against a Meridian 568.2/518 combination, the Transporter's treble reached higher and sounded less closed in, with more shimmer at the top, while the Meridian kept the richer midrange. Fine detail came through very well, and images held exact positions from left to right. It is tempting to credit the clocking and the quiet supplies for that steadiness, though no listening comparison can prove the link.

The reservations deserve equal attention. Beside the DAC3, the Transporter gave up physical weight in the lowest bass and some of the distance between soft and loud, a difference put down to the Bel Canto's more robust active output stage. On coaxial and TosLink sources it also sounded slightly more mechanical. The tube-output Wavelength Brick, a USB converter, drew the space behind the performers more fully. One owner called the Transporter a bit analytical. Another found it thin beside a PS Audio DL-III, which threw a larger stage. A third rated the internal converter good but not great, and held that an external one could better it.

These complaints come from different rooms, yet they lean the same way: toward a tidy, lightly built presentation that draws the outline of an instrument more firmly than it fills in the body. A buyer whose loudspeakers and amplifier already tend in that direction should take note.

As a transport, the player meets far less resistance. Feeding a Berkeley Alpha DAC, it was found noticeably better than a Squeezebox Touch. Streaming into an MBL 1611F converter, it held its own against MBL's 1621A transport, which was clearly the better machine and cost ten times as much. An owner running S/PDIF over BNC into a Schiit Yggdrasil A2, with active ATC SCM 100 ASL loudspeakers downstream, reported excellent results and preferred the system without a preamplifier, using the Transporter's own volume control. Another credited a Kubala-Sosna 110-ohm AES/EBU cable and a Zu Audio Bok power cable with a marked improvement, a judgment that belongs to that system and that pair of ears. The AES/EBU output has earned more practical affection too: one owner valued it for letting a signal reach two rooms with separate volume controls.

There remains the argument from money, which was never a foolish one. A cheaper Squeezebox with a good external converter could come very close. One listener, having auditioned the Transporter against an SB3 feeding a Lavry DA-10, took the latter pair, mainly on cost, and heard very little between them. Another preferred the Transporter to the Lavry, the Benchmark DAC1 and the DL-III, while allowing that the differences were subtle. Still others held that a Touch with a DL-III was at least its equal, or to one ear better, for considerably less and with 24/96 playback intact.

Comparisons with grander names are no tidier. One owner thought the Transporter took the pants off Linn and had heard better only from a Benchmark converter; another preferred certain Linn DS players to it.

## How to Keep One Now

The practical counsel follows from that division. Treat the Transporter first as a transport, taking AES/EBU or BNC into a good external converter. There its digital outputs still have useful work to do, and its 24/96 limit matters only as far as one's library exceeds it. The internal converter need not be dismissed. An owner who ran the analog output at full level into an analog preamplifier, through warm-sounding interconnects, found that it rivaled other serious sources, and anyone who already has such a preamplifier can repeat the experiment for the price of an evening. Where the house allows it, Ethernet is a safer choice than the wireless link.

![Front and rear of the black version: labeled keys, central knob and chrome handles on one side; XLR, RCA, optical and Ethernet connections on the other.](../../assets/photos/fade-slim-devices-transporter-3.webp)

*Front and rear of the black version: labeled keys, central knob and chrome handles on one side; XLR, RCA, optical and Ethernet connections on the other. Photo: russandrews.com.*

Volume needs particular care. The control works digitally and truncates bits as it attenuates, so 10dB is the sensible limit, beyond which fidelity can suffer; an analog preamplifier is the better place to set listening level. There is no separate fixed-level output, but setting the control to 0dB gives the same result. Internal jumpers offer 10, 20 or 30dB of reduction, though only on the RCA outputs. Anyone running the balanced XLRs into an input too sensitive for 3V will need external attenuators, which is better learned before the first loud passage than during it.

Daily handling is best done at the front panel, with its two large vacuum fluorescent displays and its TransNav rotary encoder, a knob that pushes back against the fingers with programmed force. The supplied remote is basic and returns no information to the person holding it. The superior Duet controller was an optional extra.

Above all, a prospective owner should establish, before any money changes hands, that the server software and the home network will work with the particular unit on offer. That is the one part of the arrangement the aluminum cannot protect.

Should the server some day fall silent, the Transporter would not be quite finished. Its digital inputs were made to take a signal from any source with the right plug, and behind them sit the Jung supplies, the crystals and the quietly dressed AKM converter. The network player was the reason for building the box, and it is the half most likely to be stranded. The older, plainer trade of turning numbers into voltage may be what keeps the lights on. For a machine sold as the future of listening, that would be a curious old age, and not a dishonorable one.
