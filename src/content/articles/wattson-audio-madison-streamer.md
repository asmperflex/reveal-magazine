---
title: "Two Wolfson Chips and a Cubic Spline"
seoTitle: "Wattson Audio Madison Streamer review: owners' reports and price"
brand: "wattson-audio"
kind: "review"
layout: "noir"
ending: "balance"
next: "index"
tier: "high"
category: "digital"
product: "Wattson Audio Madison Streamer"
dek: "A small streamer in a solid aluminium billet, with a volume control of distinguished parentage."
summary: "A Swiss network DAC the size of a paperback, now owned by CH Precision and priced at £4,700. It leaves out USB, Wi-Fi and a display, and spends the money on clocks, a solid metal case and its own digital filter."
date: "2026-10-14"
updated: "2026-12-23"
readMinutes: 9
price: "£4,700 / UK, Hi-Fi News, 2026; $4,995 in the US"
priceUsd: 4995
type: "Network Streamer"
pros: ["\"Clarity I associate with today's most elite DACs\", said Stereophile", "Solid central image and low noise", "Can drive a power amplifier directly"]
cons: ["No USB, Wi-Fi, HDMI, display or handset", "The gentle filter lets more ultrasonic images through", "Little output for insensitive, high-impedance headphones"]
pull: "It cannot lower the noise of the analogue circuits that follow; no digital volume control can."
sources: [{"label": "Hi-Fi News: Madison Streamer review (2026)", "url": "https://hifinews.com/content/wattson-madison-streamer-streaming-dac"}, {"label": "Stereophile: Madison LE review (2025)", "url": "https://www.stereophile.com/content/wattson-audio-madison-le-da-processor"}, {"label": "Stereophile: Madison LE measurements", "url": "https://www.stereophile.com/content/wattson-audio-madison-le-da-processor-measurements"}, {"label": "The Absolute Sound: Madison LE and Madison amplifier", "url": "https://www.theabsolutesound.com/articles/wattson-audio-madison-le-streamer-and-madison-power-amplifier/"}, {"label": "Hi-Fi+: Wattson Audio tech talk", "url": "https://test.hifiplus.com/articles/tech-talk-wattson-audio/"}, {"label": "Naim Audio Community: Ethernet-only streamers discussed", "url": "https://community.naimaudio.com/t/which-brand-ethernet-cable-do-you-use/45461/274"}, {"label": "Head-Fi: Madison Power S", "url": "https://www.head-fi.org/threads/new-product-madison-power-s.978653/"}, {"label": "Wattson Audio: Madison document (PDF)", "url": "https://www.wattson.audio/_files/ugd/136635_fdebba66ea5b4e339967a0753f6f0054.pdf"}, {"label": "Moon Audio: Madison Streamer LE", "url": "https://www.moon-audio.com/products/wattson-audio-madison-streamer-le"}]
image: {"src": "../../assets/photos/cut-wattson-madison-front.webp", "alt": "The current Wattson Madison Streamer in light grey, with a headphone socket, four small lamps and a large black-ringed volume knob", "fit": "contain", "tone": "studio", "credit": "Hi-Fi News"}
thumb: {"src": "../../assets/photos/cut-wattson-madison-front.webp", "alt": "The current Wattson Madison Streamer in light grey, with a headphone socket, four small lamps and a large black-ringed volume knob", "fit": "contain", "tone": "studio"}
pen: "Crossfire"
---

The Wattson Audio Madison Streamer keeps expensive company. It has been compared favourably with components at four times its price. One forum list of Ethernet-only machines sets it beside Aurender and the HoloAudio Red, and Naim's ND555 has been cited against it for having the Wi-Fi it lacks. Behind it stands CH Precision, which acquired Wattson in 2024.

The comparisons keep arising because the object and its ambitions look mismatched. The Madison is a box of 174 by 52 by 185 millimetres that weighs 1.075kg and costs £4,700, €4,995 or $4,995, far above impulse purchase and well below its parent's usual territory. A buyer can reasonably ask how much of the larger firm has found its way into the smaller chassis. One reviewer called the streamer and its matching power amplifier a G-Wagon rather than an S-Class: luxurious, but built to perform. The range was meant to bring CH Precision DNA to lower-priced products, and an intention like that invites inspection, part by part.

## The Inheritance

The family connection is easiest to trace in the volume control. The Madison attenuates in the digital domain at 64-bit precision, using an algorithm developed in-house with CH Precision. Its 0.5dB steps are quoted as accurate to within ±0.1dB, and it replaces the LEEDH processing used previously. (On the earlier LE, *Stereophile* measured steps of between 0.6dB and 1dB.)

A half-decibel step is fine enough to settle on a level without hunting between too loud and too polite, and a tolerance of a tenth of a decibel means the steps are the size they claim to be. The long word length keeps the arithmetic of attenuation from discarding low-order information. It cannot lower the noise of the analogue circuits that follow; no digital volume control can. Gain structure still counts.

The product line has also been tidied. The Madison Classic and the Madison LE, or Lounge Edition, have given way to a single machine. The LE designation has gone, but every current Madison Streamer carries the improved LE circuits. Buyers of new units need not decode suffixes. Buyers of used ones should ask which version they are being offered.

Timing receives similar attention. Digital audio arrives in two families of sample rate, multiples of 44.1kHz and multiples of 48kHz, and the Madison gives each its own ultra-low-phase-noise oscillator, independently filtered. A converter turns numbers into voltage on the clock's instruction. Irregularity in that instruction becomes error in the output and, when it is audible at all, tends to blur the outlines of notes and loosen their position between the loudspeakers. With two dedicated oscillators, neither family has to be derived from a clock better suited to the other.

The chassis is machined from a solid aluminium billet, chosen for mechanical damping and electromagnetic shielding. The power supply is an external 5V DC unit, which keeps mains conversion outside the case and away from the converters.

Total harmonic distortion is quoted at 0.001%, and signal-to-noise ratio at better than 120dB, A-weighted. Those figures describe a quiet, low-distortion source without describing how it sounds. For that, the filter is the better place to look.

![The earlier Madison Lounge Edition, with its name in script on a pale metal front](../../assets/photos/cut-wattson-madison-le.webp)

*The earlier Lounge Edition. Its circuits are now standard and the script has gone. Photo: moon-audio.com.*

<!-- cut -->

## Interpolation as Position

Every oversampling converter has to calculate values between the recorded samples. The method chosen is a statement of priorities.

Many filters favour the frequency domain: flat to the top of the band, steep beyond it. The price is paid in time. A sharp linear-phase filter rings both before and after a transient. Post-ringing has some cover, since real instruments also continue after they are struck, but pre-ringing has none. Nothing acoustic announces a rimshot before the stick lands.

Wattson's answer is its own upsampling filter, called Spline. It uses cubic-spline interpolation, fitting smooth curves from sample to sample, and is optimised for time-domain accuracy, with pre- and post-ringing minimised. Interpolators of this kind usually give up some steepness and image rejection in exchange. Wattson specifies no frequency response, but *Stereophile* measured the exchange on the LE: one cycle of ringing either side of an impulse, a gentle roll-off at the top of the audio band with CD data, and the ultrasonic image of a 19.1kHz tone only 10dB down. That is what the choice costs, and it is largely above hearing. The rimshot should arrive without a faint precursor, and its decay should owe as little as possible to the filter.

The machinery behind this is divided. A Texas Instruments Sitara processor forms the base of the proprietary streaming engine, while ARM and SHARC DSPs handle the Spline filter. Because Wattson wrote its own filter, it is not confined to the interpolation options built into a DAC chip.

![The red circuit board of the Madison Streamer, with gold output sockets along one edge](../../assets/photos/melt-wattson-madison-board.webp)

*The whole streamer on one red board. Outputs line the top edge; the two halves of the analogue stage mirror each other. Photo: Hi-Fi News.*

Conversion falls to two WM8742 chips, Wolfson parts now under the Cirrus Logic name, one per channel. This dual-mono arrangement reduces the opportunity for one channel to intrude on the other. A fully symmetrical balanced analogue stage follows, delivering 4.0V RMS from the XLR sockets and 2.0V RMS from the RCAs at digital full scale.

What reviewers report is consistent with that layout. The streamer has earned particular credit for a solid central image and for its soundstage. A centred voice is a stern test of whether two channels are behaving identically, since a mismatch in level pulls it to one side and a mismatch in timing smears it. Separate converters, symmetrical output circuitry and independently filtered clocks are sensible places to look for the cause, though no listening impression can apportion the credit among them.

The other telling word is "straight", which one reviewer used with a caution attached: the Madison may need loudspeakers capable of supplying the warmth a listener wants. The designers' stated aim is a neutral, time-coherent sound without digital harshness or coldness, and an analogue feel that carries emotion instead of advertising technique. Both accounts can hold. A source may be free of glare and still decline to thicken a thin recording. Owners who want more body in cellos and baritones should look for it in the loudspeakers, because the streamer will not cover for a lean pair.

Herb Reichert, who reviewed the LE for *Stereophile* in 2025, chose livelier words. He wrote of flow, presence and vibrancy, and of "a clarity I associate with today's most elite DACs", and preferred it to a Denafrips Terminator Plus fed by a Roon Nucleus+.

## The Short List

The omissions are easily counted: no USB input, no Wi-Fi, no Bluetooth, no HDMI ARC, no display and no physical remote control.

What remains is an RJ45 Ethernet port at 100Mbit/s, a coaxial S/PDIF input and a TOSLink input. Over the network the Madison accepts PCM to 32-bit/384kHz and DSD256; over S/PDIF the ceiling is 24-bit/192kHz. It supports UPnP/DLNA, AirPlay, Tidal Connect and Qobuz Connect, is Roon Ready, and works with Audirvana.

![The rear of a Madison streamer: power, network, optical and coaxial inputs, then XLR and RCA outputs](../../assets/photos/cut-wattson-madison-rear.webp)

*The short list, from behind: one network socket, two digital inputs, two kinds of output. Photo: absolutehiend.com.*

Each absence has a cost, and the owner pays it. A computer cannot feed the Madison by USB. A room without a network cable needs one run to it, or a wireless bridge of the owner's choosing. A television with only HDMI ARC must look elsewhere. Wired connection is consistent with high-end streaming practice, but the Naim shows that leaving Wi-Fi out is a choice and not a law.

Without a screen or a handset, the work moves to a phone. Qobuz and Tidal access is set up through the Wattson Music app, and first contact can confuse if the phone and streamer sit on different networks. Check that before suspecting anything else, particularly in a house with a separate guest network.

The app has faults of its own. Its volume slider is tiny and sensitive, so a careless thumb can produce an abrupt jump in level. With a power amplifier connected directly, that deserves respect: start low and move slowly. The app has also been known to drop its connection, a habit attributed to version 1.0 software. There is some irony in a volume control accurate to a tenth of a decibel being governed by a target smaller than the thumb that must find it.

The choice of protocol affects the result. AirPlay sounds more forward than the other routes and resolves less at low level. Expect voices pushed toward the listener, and less of the faint material behind them, such as the last of a hall's reverberation. It suits convenience and a visitor's playlist. It is the wrong basis on which to judge the machine.

The "acoustic correction" settings, Near-Wall and Corner, both notably reduce low-frequency output. Where a loudspeaker must live against a boundary, that may be welcome, since walls and corners reinforce bass. Where placement is free, leave them off.

The headphone output is a 6.35mm socket, with no balanced 4.4mm alternative. It provides 150mW into 32 ohms, 50mW into 150 ohms and 10mW into 600 ohms. The first figure is comfortable for many headphones. The last is modest, and owners of insensitive high-impedance designs should do the sums before assuming enough level.

## In Company

The Madison was drawn with a partner in mind. Run its XLR outputs into the matching Madison Power Amplifier, use the variable output, and the streamer becomes the preamplifier. One reviewer also fed JL Audio f110 subwoofers from the RCA sockets at the same time, which makes a full-range system with no separate line stage to buy. The duo has been described as joining tube-like warmth and imaging to solid-state control and dynamics, an uncommon pairing at the price. That verdict belongs to the pair, however, and should not be transferred whole to the streamer in someone else's system.

With an integrated amplifier the instruction changes. One reviewer began with a Western Electric WE-91. Into any preamplifier or integrated, fixed output is preferred, leaving one volume control to do the work. This avoids attenuating twice and keeps the signal well above the noise of what follows. The Madison power amplifier, run at 26dB gain, was also set against a Western Electric 91E 300B integrated and clearly bettered it for dynamics. That finding concerns amplification, and says nothing about the streamer.

At Elecson in Paris, the Madison streamer and amplifier drove Focal Sopra 2 loudspeakers standing 80cm from the rear wall. The Focal's top end can be bright. Here it was gentler without losing its brilliance: the treble kept its light and shed some of its edge. A filter that limits ringing is a plausible contributor, and so is the amplifier. One session cannot separate them.

The same caution applies to software. Roon, run from a Nucleus Titan, has been praised, as has Qobuz Connect, which was reported to offer slightly better clarity and detail even though Roon's interface was preferred for browsing. In one desktop system the Wattson Music app on iOS sounded richer and livelier than Roon. These are small differences from particular installations. Try the alternatives on a recording you know, at matched level.

The optional Madison Power S supply costs £2,350 or $2,495. It combines switching and linear stages, with discrete bipolar transistor regulation and additional filtering. Listeners credit it with a lower noise floor, more dynamic headroom and sharper spatial cues, which in practice should mean quieter gaps, more room for peaks and players more clearly placed. It also takes the total to £7,050 or $7,490. That is a different purchase from the one that began at £4,700, and should be weighed as one.

The order of spending follows from this. Pay for the Ethernet cable run first, because nothing works properly without it. Choose loudspeakers with enough body of their own. Live with the supplied power unit for some months, and consider the Power S only when the rest of the system has stopped changing. Anyone who needs USB or built-in Wi-Fi has already had an answer, and a polite one.

What lingers about the Madison is where its makers chose to spend. Much of the effort went into things no visitor will notice: the curve drawn between two samples, a second oscillator for the other family of sample rates, half a decibel that really is half a decibel. A screen would have been easier to sell. The owner is left with a small metal box that offers almost nothing to look at, and must decide whether that is an omission or an instruction.
