---
title: "One Kilogram of DAC Counts to 768"
seoTitle: "M2Tech Young review: owners' reports and price"
brand: "m2tech"
kind: "review"
layout: "gallery"
ending: "night"
next: "feature"
tier: "high"
category: "digital"
product: "M2Tech Young"
dek: "A small Italian converter with big numbers, and owners who spent years improving the power that feeds it."
summary: "A compact USB converter from 2010 that took 384kHz files before most people owned any. It cost about €1,100, sounds smooth and clear, and repays a better power supply."
date: "2026-11-21"
updated: "2026-12-23"
readMinutes: 9
price: "€1,100 / Germany, Connect"
priceUsd: 1800
type: "Reference DAC"
pros: ["Neutral, with a midrange SoundStage! called gorgeous", "Accepts 384kHz files over USB", "Very low noise on two test benches"]
cons: ["No balanced output and no remote control", "Less deep bass than dearer converters", "The supplied power adaptor is the weak link, owners say"]
pull: "The DC inlet, so modest on the back panel, is where owners have tried to close that distance."
sources: [{"label": "The Art of Sound: M2Tech Young", "url": "https://theartofsound.net/forum/archive/index.php/t-8243.html"}, {"label": "Steve Hoffman Music Forums: Young MkIV", "url": "https://forums.stevehoffman.tv/threads/m2tech-young-mkiv-revision-b-review.1211618/"}, {"label": "Head-Fi: M2Tech Young 384/32", "url": "https://www.head-fi.org/showcase/m2-tech-young-384-32-d-a-converter.15591/"}, {"label": "Aktives Hören (Germany)", "url": "https://www.aktives-hoeren.de/viewtopic.php?p=35963#p35963"}, {"label": "Connect (Germany): M2Tech Young test", "url": "https://www.connect.de/testbericht/im-test-d-a-wandler-m2tech-young-1126654.html"}, {"label": "Manunta Audio: about the company", "url": "https://manunta-audio.com/chi-siamo/"}, {"label": "SoundStage! Hi-Fi: M2Tech Young review (2011)", "url": "https://soundstagehifi.com/index.php/equipment-reviews/325-m2tech-young-digital-to-audio-converter"}, {"label": "Stereophile: M2Tech Young, measurements", "url": "https://stereophile.com/content/m2tech-young-da-processor-palmer-power-station-battery-power-supply-measurements"}]
image: {"src": "../../assets/photos/cut-m2tech-young-original.webp", "alt": "Two M2Tech Youngs side by side: the back with RCA outputs and digital inputs, and the front with a blue display behind black mesh", "fit": "contain", "tone": "studio", "credit": "theabsolutesound.com"}
thumb: {"src": "../../assets/photos/cut-m2tech-young-original.webp", "alt": "Two M2Tech Youngs side by side: the back with RCA outputs and digital inputs, and the front with a blue display behind black mesh", "fit": "contain", "tone": "studio"}
pen: "Crossfire"
---

768kHz looks like a misprint. The case in question is 200mm wide, 200mm deep and 50mm high, weighs about a kilogram, and carries a USB input whose own specification stops at 384kHz.

The figure is correct. The box around it was priced at €1,100 in Germany and $1,800 in the United States, and it was made for the listener whose music already lived on a computer. It describes what happens inside M2Tech's Young, where a Texas Instruments PCM1795, a 32-bit converter chip, is run in a non-conventional mode that permits internal operation at 768kHz. Ahead of it sits a custom FPGA, which carries out the oversampling through minimum-phase filters written for sound quality and a low noise floor.

None of this shows from the outside. The brushed aluminium box takes DC, between 15 and 18 volts, and draws 240mA at 15 volts: less than four watts. There is no mains transformer inside to admire or to lift. For a converter that caused a stir in late 2010 by accepting files few people owned, the Young is almost taciturn.

## The arithmetic inside

A chair designer who finds an unusual load path has to make every other joint answer to it. A high internal sampling rate asks the same of a converter. The number is only as good as the timing that drives it, the cleanliness of what reaches it and the stage that carries its output to the outside world.

Timing comes first. The Young's USB input is asynchronous and based on M2Tech's own hiFace technology, so the converter does not take its tempo from the computer. It requests data as it needs it, against its own reference. That reference is in fact two precision clocks, one for multiples of 44.1kHz and one for multiples of 48kHz, and neither family of recordings has to be derived from the other's arithmetic. M2Tech describes the Young 384/32 as the first consumer D/A converter to accept 384kHz files over asynchronous USB.

A computer is also an electrically busy neighbour. Analog Devices iCoupler chips provide galvanic isolation at the USB input, passing data across a barrier with no direct electrical connection. The music is meant to cross; the computer's ground noise is meant to stay at home.

M2Tech was equally particular about oversampling, writing its own filters for the FPGA and choosing a minimum-phase design. Such a filter places its ringing after a transient, where a conventional linear-phase type divides it before and after. The decision concerns how a plucked string or a rimshot begins: whether the stroke arrives out of silence or is preceded by a faint ripple of its own making. It is as much a matter of form as the radius on a table edge.

The output buffer uses a special operational amplifier with its output stage biased in class A, chosen for low noise and low distortion. The published figures are a signal-to-noise ratio of 121dB (A-weighted, 192kHz, 24-bit, 20kHz bandwidth) and THD+N of 0.0003% at 192kHz and 24-bit. The magazine *Connect* put the unit on its bench and obtained 122dB for signal-to-noise, a decibel to the good. *Stereophile* also found very low noise, a source impedance of about an ohm and resolution of 19 to 20 bits, with a filter that leaks a little at 44.1kHz.

The bench also found a blemish: a slight ripple in the response at 44.1kHz, the sampling rate of every CD rip. Revised filter software was to address it, and arrived after the measurement but before *Connect*'s listening test. Here is one consequence of putting a filter in programmable logic. Its shape can be redrawn after the object exists, which is a comfort to the owner and a complication for the reviewer, whose measurements and listening notes may describe two different revisions of the same box.

The published response is 10Hz to 20kHz within +0.1/-0.5dB at a 44.1kHz sampling rate, and 10Hz to 90kHz within ±0.1dB at 384kHz. The second line is where the high rates show on paper. The first is where most listeners will spend their evenings.

<!-- cut -->

## A small square case

Seen from above, the Young is a perfect square, a disciplined footprint for a component with five digital inputs: coaxial S/PDIF on both RCA and BNC, AES/EBU on XLR, Toslink optical and USB. Providing both RCA and BNC is a pleasing piece of pedantry. It accommodates the domestic habit and the technically tidier connector without asking the owner to buy an adaptor.

The inputs are not equals. USB takes 16 to 32 bits, and it alone carries 352.8 and 384kHz. The S/PDIF, AES/EBU and optical sockets take 16 to 24 bits, and Toslink omits 176.4 and 192kHz. The back panel has a hierarchy, with the computer at the top of it.

The way out is much plainer: single-ended RCA, and nothing else. The original Young has no balanced XLR output, and for at least one prospective buyer that settled the matter. He did not purchase it. Anyone with a fully balanced preamplifier should weigh the same point.

![The backs of two stacked M2Tech units: a Young DSD with XLR outputs above a Van der Graaf power supply](../../assets/photos/fade-m2tech-young-dsd-back.webp)

*The later Young DSD, not the model discussed here, on top of M2Tech’s own Van der Graaf power supply. It gained the balanced outputs the first Young lacked. Photo: m2techusa.com.*

That single exit is well judged electrically. The published output is 2.65Vrms, or 7.5V peak to peak, at full scale; *Connect* quoted 2.4V and measured an output impedance below 1 ohm. Together these make a passive preamplifier a viable partner. A passive control can only take voltage away, so it helps to begin with some in hand, and a source impedance that low is barely troubled by the attenuator it has to drive. An owner who wants a short chain can build one from converter, attenuator and power amplifier, provided the amplifier's input sensitivity and impedance suit the arrangement and the cable after the attenuator is kept short.

Volume raises the usual anxiety about digital attenuation discarding bits. One German user compared digital and analogue volume control with the Young and heard no difference, with the sensible condition that attenuation was not extreme. It is one pair of ears and a bounded finding, but it does suggest that moderate trimming need not be a source of guilt.

As an object, then, the Young spends its effort inward, on the filter code, the clocks, the isolation and the output stage. It does not spend it on mass, or on a power supply of any visual consequence. *Connect* tested it at €1,100, *Hi-Fi Choice* at £1,200 and *SoundStage!* at $1,800. The case is the same size in every currency.

## The number meets the computer

A rate that few machines were prepared for has to be introduced to them. Here the Young's difficulties begin, and they follow directly from its ambition.

The good news first. *Connect* reported that the Young accepted 384kHz files through the supplied three-metre USB cable once the appropriate driver was installed. The final clause matters. So does a finding from another professional review, whose test unit took 384kHz without complaint and would not recognise 352.8kHz, the higher multiple of the CD family and a rate the specification includes. Anyone with files at that rate should try one before buying.

*Connect*'s own laboratory met a different obstacle. Its PC would not work with the M2Tech drivers, and the USB jitter measurement had to be postponed. The gap falls in an awkward place. The asynchronous interface and its two clocks are central to the design, and a buyer has no jitter figure from that session to set beside them.

Windows XP owners needed M2Tech's proprietary Kernel Streaming drivers. A German user pointed out the corollary: WASAPI, the other route an audio-minded Windows user might name, was irrelevant on XP. Buffering needed attention too. At the recommended minimum setting, one German listener had dropouts when the laptop was busy with something else. A larger buffer is the obvious thing to try, along with leaving the machine alone while it plays.

In Foobar, the driver offered output at 8, 16, 24 and 32 bits, according to another German report. At 8 bits there was audible quantisation noise, which vanished with dither enabled. Nobody buys a 32-bit converter to feed it eight, but the experiment is a neat demonstration that a menu on the computer can undo, or rescue, what the hardware is trying to do.

Installation is a form of design as well, even if nobody photographs it. One user who compared the two found that the Young needed a little more nudging than the Benchmark DAC, which installed without fuss.

The USB socket can also be bypassed altogether. One user reported that a Manunta EVO DDC3 converter, feeding the Young's AES/EBU input, sounded better than the original Young's own USB or S/PDIF connections. It is a second box to house and pay for, and AES/EBU stops at 24 bits and forgoes the two highest sampling rates. For a library made of CD rips and 24-bit files up to 192kHz, that sacrifice is theoretical.

![A later M2Tech Young with a silver case, display, headphone socket and volume knob](../../assets/photos/cut-m2tech-young-later.webp)

*A later version, not the model discussed here: display, knob and headphone socket have all arrived. Photo: m2techusa.com.*

## Where it sits

What does the arithmetic sound like? One professional reviewer described a large stage on which the instruments kept their size in every sense: scale did not thin their intensity, blur their contours or make them less tangible. The same account found that the Young followed pitch and rhythm more accurately than other converters in its price class.

Those observations can be laid alongside the engineering, with due caution, since no listening test isolates a single part. Firm contours are what one hopes for from a filter that adds no ringing ahead of a transient. Secure pitch and rhythm are what two dedicated clocks and an asynchronous link are there to protect. And a wide stage peopled by solid instruments, rather than by outlines, sits comfortably with a published 121dB signal-to-noise ratio, which leaves a decaying piano note room to die away.

Against the Benchmark DAC, one comparison found the Young mellower and smoother, with the better midrange. That may tilt the choice for a listener whose shelves run to voices and violas. The Benchmark had the more authoritative bass and the lower noise, which may tilt it back for anyone who starts with the double basses. The noise deserves attention, because it is the one point on which the Young's handsome bench figure and its reported character pull in different directions.

*SoundStage!* called it neutral, with a gorgeous midrange, but heard deeper bass from an Audio Research converter that cost $4,995. Higher up the ladder the answers are frank. In one multi-DAC audition, the Calyx was placed two clear notches above the Young, and the Wyred 4 Sound was felt to justify its higher price. Another assessment called the Young very transparent and neutral, possibly the most resolving converter at around £800 at the time, and still short of the best at £900 and above. One reviewer was warmer, judging it flexible, future-proof and far better than its price would lead one to expect. These positions are compatible. A product can be exceptional in its bracket and beaten just above it.

The DC inlet, so modest on the back panel, is where owners have tried to close that distance. The Young will run for at least four hours from a Palmer battery pack, which charges when the session is done. A battery takes the mains out of the listening hours, at the price of one more object and a clock of a different kind to watch.

The other route is a linear supply. One owner reports that performance seemed to improve with a good 18-volt linear unit in place of the supplied wall wart; 18 volts is the top of the specified range, so there is no margin for a careless choice. The same owner says his Young has beaten DACs costing over ten times more. That is a large claim for a small box, and the Calyx audition is a useful counterweight to it.

Perhaps the more interesting thing about his story is where the improvement came from. The Young's headline number was settled at the factory, deep in a chip and a block of code. Much of what its owners went on to argue about lay outside the case: a driver, a buffer setting, a second converter, a better source of 18 volts. M2Tech built a box that counts to 768, then left the listener to discover how much depends on what is plugged into the back.
