---
title: "The Vault and the Wall: Wadia's 2000 Decoding Computer"
seoTitle: "Wadia 2000 Decoding Computer review: owners' reports and price"
brand: "wadia"
kind: "review"
layout: "ledger"
ending: "brief"
next: "price"
tier: "high"
category: "digital"
product: "Wadia 2000 Decoding Computer"
dek: "A 1990 converter that treated the disc as a problem in curve fitting and changed the argument."
summary: "Wadia Digital's first product had 44,100 chances a second to be wrong. That was how often it solved a 12th-order polynomial, looking for the smooth line that a handful of Compact Disc samples implied but did not contain."
date: "2026-07-20"
updated: "2026-12-23"
readMinutes: 8
price: "$7,770 / US, Stereophile, January 1990"
priceUsd: 7770
type: "Reference DAC"
pros: ["Pioneering time-domain filter", "Upgradable software", "Very low output impedance, balanced and unbalanced"]
cons: ["Gently rolled off above 10 kHz", "Overtaken by cheaper processors, Stereophile found", "Accepts only glass fibre without its interface"]
pull: "Which smooth line would best pass through the neighbourhood of these points?"
sources: [{"label": "Stereophile: Wadia 2000 review (January 1990)", "url": "https://www.stereophile.com/content/wadia-2000-decoding-computer"}, {"label": "Stereophile: Wadia 2000 specifications", "url": "https://stereophile.com/content/wadia-2000-decoding-computer-specifications"}, {"label": "Hi-Fi Advice: a history of Wadia Digital", "url": "https://www.hifi-advice.com/blog/wadia-digital-history/"}, {"label": "Audiogon Bluebook: Wadia 2000", "url": "https://www.audiogon.com/bluebook/brands/wadia/products/wadia-2000"}, {"label": "What's Best Forum: the early Wadia products", "url": "https://www.whatsbestforum.com/threads/the-early-wadia-products.38469/#post-954521"}, {"label": "Head-Fi: an owner compares converters", "url": "https://www.head-fi.org/threads/metrum-acoustics-octave.561674/page-3"}, {"label": "Audio Science Review: Wadia circuit discussion", "url": "https://www.audiosciencereview.com/forum/index.php?threads/looking-for-wadia-850-cd%E2%80%99s-circuit-diagram.57732/#post-2111190"}, {"label": "Wadia: company history", "url": "https://www.wadia.com/en-us/corporate/history"}]
image: {"src": "../../assets/photos/cut-wadia-2000-decoding-computer-front.webp", "alt": "The Wadia 2000: a broad, low black box with a brushed lid, red status lights at the left and the name at the lower right", "fit": "contain", "tone": "studio", "credit": "Stereophile"}
thumb: {"src": "../../assets/photos/cut-wadia-2000-decoding-computer-front.webp", "alt": "The Wadia 2000: a broad, low black box with a brushed lid, red status lights at the left and the name at the lower right", "fit": "contain", "tone": "studio"}
pen: "Owners' Dossier"
---

Wadia Digital's first product had 44,100 chances a second to be wrong. That was how often it solved a 12th-order polynomial, looking for the smooth line that a handful of Compact Disc samples implied but did not contain. Most digital engineers of the late 1980s were building walls. Wadia was trying to spring a vault.

The wall was the brick-wall filter, a steep cut just above the audible band that held back the by-products of sampling and brought phase shift and ringing with it. Masonry of that kind works, but whatever stands close to it lives in its shadow. A vault is set out differently. The builder fixes the points already known, then finds the one continuous curve that passes through them without a kink, and the strength lies in the shape. The arithmetic is harder, and the mason must believe in the line before there is any stone to show for it.

Wadia's line was an algorithm called Frenchcurve, a name it shares with the draughtsman's template. The masons were engineers from 3M's digital telecommunications division. What they raised was the Wadia 2000 Decoding Computer.

## Out of Telecommunications

To most listeners of the period, a digital-to-analogue converter was not a thing at all. It was a stage inside the CD player, unseen and unnamed, bought along with the drawer and the laser. The idea that conversion deserved its own enclosure, its own power supply and its own price was still young, and the 2000 was an early and prominent argument for it.

Its authors came from a trade in which a digital signal is something to be processed, reshaped and recovered with mathematics. Early CD players had disappointed them. They treated the disappointment as an engineering problem, and in particular as a problem of time: when a transient arrived, what happened immediately before and after it, and how much of that had the filter put there?

The 2000 is usually dated to 1989, though some accounts say 1988. Its price moves about as well. Stereophile listed it at $7,770 in 1990, Audiogon gives a retail figure of $7,450, and a later Stereophile article speaks of an $8,500 price tag. On any of those figures, a buyer was paying dearly for a box that played nothing by itself. It needed a transport in front of it and an amplifying chain behind.

In return came a proposition: that CD could hold a listener's attention as music, and that the route there ran through computation. The word "computer" on the product was accurate. This was a machine that worked something out.

## Sixty-Three Points from One

A CD supplies 44,100 samples per second for each channel. Between any two of them the disc says nothing. One established answer was a finite impulse response (FIR) digital filter, which computes new values by weighting a run of neighbouring samples, with an analogue filter to remove what remained. Such a filter can be made very flat and very steep in the frequency domain. It pays in time, where a sharp impulse acquires a train of small oscillations, some of them arriving ahead of the event that caused them.

Wadia asked a different question of the same data. Which smooth line would best pass through the neighbourhood of these points? Frenchcurve, which included a portion called CSpline, was a proprietary "best-fit" resampling method running on the machine's DSP chips. For every original sample it derived 63 intermediate points. That is 64-times resampling, and it kept the processors busy at more than 72 million instructions per second.

All this labour in the digital domain bought simplicity in the analogue one. The by-products of resampling were now centred at 2.82 MHz, 64 times the CD's own sampling rate. A filter need not be steep to deal with something so distant. It can begin late and descend gently, so simple analogue filters were enough. The wall had been moved so far off that a low fence would serve.

<!-- cut -->

The intended gain lay in the shape of events. Impulses and square waves were to come through with their form preserved, free of the ripples a sharp filter writes around them. In music, that concerns the instant a stick meets the rim of a snare, or a hammer meets a piano string, and the quiet that ought to come just before. The design sought to let sounds start when they started. The same reasoning applies at the other end of a note, where a cymbal should fade at its own pace, with nothing added by the filter on the way down.

The cost was known and accepted. The 2000 rolls off gently above about 10 kHz, a trait noted in professional review and a deliberate exchange for accuracy in time. That top octave holds the shimmer of a ride cymbal, the rasp of a muted trumpet's highest overtones and the faint grain of bow hair on a violin's E string. Take a little away and massed strings may lose some bite, while a closely miked cymbal sits further back in the mix. The basic pitch of every instrument lies well below the affected region, so the change is one of finish more than substance.

It follows that partners matter. A system already shy in the treble may turn the 2000's restraint into dullness. A bright one could find in it a useful correction.

At the output the published figures are exact. Balanced and unbalanced connections are both provided, with maximum levels of 5 volts and 2.5 volts RMS respectively, from an output impedance of 3.5 ohms. A source impedance that low makes light work of long cables and of almost any preamplifier input. The balanced level deserves a moment's thought, since a line stage with generous gain may leave its volume control working in a narrow arc near the bottom.

## Four Boxes and a Thread of Glass

With its coaxial interface, the 2000 occupies four enclosures. The decoding computer is broad and low, 17 inches wide, 2.5 high and 12 deep. Its power supply sits apart in a case of 8 by 4.5 by 13.75 inches. The DigiLink 30 interface measures 8.5 by 2.5 by 10 inches, and it has a supply of its own at 5 by 2.75 by 11. A CD player performed the same task out of sight. Quoted weights vary, from 20 pounds in one listing to 13 kilograms for the system in another.

There is sound sense in the separation. Housing a power supply in its own case puts physical distance between its electrical noise and the circuits that handle the signal. It also asks for shelf space, mains sockets and some patience with cabling, which is the bill that comes with the arrangement.

What joined the computer to the outside world was glass. The decoder accepts AT&T glass fibre and nothing else. The DigiLink 30 takes an ordinary coaxial digital stream, the multiplexed left and right data of SPDIF, and converts it to light for the last part of the journey. Glass carries no electrical current, so the fibre itself offers no conductive path for noise between the boxes at either end.

For anyone buying today, the lesson is practical. Confirm that the interface and its supply are in the carton, or that the transport has the matching glass output. One seller has put the warning in as many words: only the AT&T input is there.

That same seller offers the decoder with a WT2000s transport, a DigiLink 40 and a slimline PSM201C supply, which shows how a chain could be assembled within the family. Another owner reports that his or her unit has been brought up to the final version of its operating software. It is a detail worth asking after, since in a machine defined by its software, the revision is part of the circuit.

The choice of source has one firm boundary. The 2000 accepts sampling rates of 32, 44.1 and 48 kHz, which suits it to classic CD systems and shuts out high-resolution files at higher rates. A streamer might serve if it can be set to deliver a permitted rate through a suitable interface, but that should be established before money changes hands.

Within the company's own line stood the Wadia 1000 Decoding Computer, a less expensive sibling. The 2000 raised the resampling to 64 times, added optical and digital input switching, and moved its power supplies into separate enclosures. The extra money went into arithmetic and into metalwork.

The glass link also bears on how the 2000 was judged. Stereophile, in its follow-up assessment, noted that it had never auditioned the processor through the fibre-optic interface that was standard on Wadia's transports. The magazine's verdict therefore describes the decoder without the connection its maker would have expected inside an all-Wadia chain.

## "Ancient," Said the Company

Digital equipment ages by a harsher calendar than loudspeakers or turntables, and the 2000 learned this early. By the time of that follow-up, a representative of Wadia was calling its circuitry "ancient" beside the company's current production. The magazine found that other processors, many of them costing less than the 2000's $8,500, were by then superior. A house that has moved on seldom defends its first building.

Some owners defended it instead. One came to the 2000 from an analogue front end built on Linn, Breuer and Koetsu, and prized in the Wadia a sound that recalled vinyl without the hiss, crackle and pop. It is an intelligible report. A relaxed top octave and a design centred on the shape of transients could plausibly feel familiar to ears trained on a moving-coil cartridge.

Another owner feeds the 2000 from a Wadia 8 transport and keeps it alongside a Theta Casablanca V, a preamplifier and processor with its own conversion. The Wadia is brought in when a softer, more melodious presentation is wanted. Used this way, the old decoder becomes an alternative voice, chosen by mood and by recording. An early CD with glassy violins would be the obvious candidate.

Set directly against newer converters, it fares less well. In one owner's comparison, the 2000 faced a Casablanca V, with its Burr-Brown PCM1792 converters, and a Lumin T2 streamer, with a pair of Sabre 9028 devices. The Wadia was judged softer and duller. The Theta was often harsh and bright. The Lumin usually sounded best, although its retrieval of detail was inconsistent. The conclusion was that conversion had advanced and that a modern DAC was needed.

That judgement should stand at full strength. Yet the softness sought on one evening and the dullness regretted on another may well have the same cause, and the gentle descent above 10 kHz is the first suspect in both cases. What changes is the disc, the company it keeps and the patience of the person in the chair.

The 2000 itself did not stand still. One listing describes a later variant in the series working at 22 bits with 64-times oversampling, where the earlier figure had been 18 bits, an arrangement Stereophile likened to the Wadia 27. Anyone shopping the used market should establish exactly which version is on offer, along with its software and its interface.

Those who want current resolution and current formats should look to current machines. The 2000 has a narrower appeal, and a more interesting one. Few components let you trace so directly the path from a complaint about early digital sound to the mathematics proposed as a cure, and from there to the price of the cure, which can be found on the frequency scale at about 10 kHz. For a listener with shelves of CDs, a glass-equipped transport and a system with treble to spare, that is an argument worth hearing in person.

Its makers, for their part, left room for the other side. The handbook explains that the DSP chips could be programmed to run a conventional 192-tap FIR low-pass filter, held in eight 16k EPROMs. Having gone to such trouble to raise a vault, Wadia left the owner a way to build the wall.
