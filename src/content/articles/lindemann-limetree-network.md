---
title: "Lindemann's Limetree Network Can Turn Every File Into One Bit"
seoTitle: "Lindemann Limetree Network review: owners' reports and price"
brand: "lindemann"
kind: "review"
layout: "ledger"
ending: "balance"
next: "feature"
tier: "high"
category: "digital"
product: "Lindemann Limetree Network"
dek: "A small streamer that can turn everything it receives into DSD."
summary: "Send Lindemann's Limetree Network a 24-bit recording and, if you ask it to, it will throw away 23 of the bits. With the conversion switched on, whatever file arrives, be it a CD rip at 16 bits and 44.1 kHz or a high-resolution transfer at many times that rate, passes into a re-sampler and is recalculated as a stream of single bits running at DSD256."
date: "2026-09-19"
updated: "2026-12-23"
readMinutes: 9
price: "€895"
type: "Network Streamer"
pros: ["Better than a typical Raspberry Pi player, in review", "Solid once connected"]
cons: ["First setup can be stubborn", "Cannot feed another converter"]
pull: "Lindemann's stated aim is a more analogue, transparent sound."
sources: [{"label": "lindemann-audio.de", "url": "https://lindemann-audio.de/en/index.php/detail/018d835ab94f708d9aee7ff355262b81"}, {"label": "Enjoy the Music: Lindemann Audio Limetree Digital Network Player Review", "url": "https://enjoythemusic.com/magazine/equipment/0719/Lindemann_Audio_Limetree_Digital_Network_Player_Review.htm"}, {"label": "Audiogon", "url": "https://forum.audiogon.com/users/whatsaftumch/posts"}, {"label": "Naim Audio Community: limetree bridge with nd555", "url": "https://community.naimaudio.com/t/limetree-bridge-with-nd555/38109/637"}, {"label": "Naim Audio Community: limetree bridge with nd555", "url": "https://community.naimaudio.com/t/limetree-bridge-with-nd555/38109/630"}, {"label": "Naim Audio Community: lindemann limetree network mk2", "url": "https://community.naimaudio.com/t/lindemann-limetree-network-mk2/37355/3"}, {"label": "lowbeats.de: test lindemann limetree network top streamer fuer 900 euro", "url": "https://www.lowbeats.de/test-lindemann-limetree-network-top-streamer-fuer-900-euro/2/"}, {"label": "ihodomi.com: lindemann limetree network", "url": "https://ihodomi.com/en/categories/multimedia/lindemann-limetree-network.html"}]
image: {"src": "../../assets/photos/fade-lindemann-limetree-network-1.webp", "alt": "The bit and the switch: a later version of the Limetree Network, with its red toggle, its on, SR and DSD indicators and two round black ports on the front panel", "fit": "cover", "tone": "graphite", "credit": "Lindemann"}
thumb: {"src": "../../assets/photos/fade-lindemann-limetree-network-1.webp", "alt": "The bit and the switch: a later version of the Limetree Network, with its red toggle, its on, SR and DSD indicators and two round black ports on the front panel", "fit": "cover", "tone": "graphite"}
pen: "The Long Read"
---

Send Lindemann's Limetree Network a 24-bit recording and, if you ask it to, it will throw away 23 of the bits. With the conversion switched on, whatever file arrives, be it a CD rip at 16 bits and 44.1 kHz or a high-resolution transfer at many times that rate, passes into a re-sampler and is recalculated as a stream of single bits running at DSD256. For material in the 44.1 kHz family, that means some 11.3 million yes-or-no decisions per second in each channel. Only then does the music reach the pair of converter chips that will turn it into voltage.

By that point the chips have less to do. They act as filters, one serving the left channel and one the right. Nobody is obliged to use them this way: bit-perfect PCM remains a setting away.

## The Arithmetic of One

Giving up 23 bits of word length sounds like vandalism, but the arithmetic is kinder than it looks. A 1-bit stream does not describe each instant of a waveform with a long binary number. It describes the waveform through the density of its pulses, and relies on noise shaping to push the large error of so coarse a measure far above the range of hearing. Resolution is traded from amplitude into time. The wager behind the Limetree Network is that a small, affordable digital source has more to gain from getting time right.

The signal path gives the idea physical form. An ARM-core processor running embedded Linux handles network and files. It is not a Raspberry Pi, a distinction worth drawing in a field where many compact streamers begin as one. Lindemann's own signal-processing circuitry follows, with an AK4137 re-sampler feeding two AK4452 converters in dual differential mono. Each channel has a chip to itself and runs it differentially, an arrangement intended to cancel errors common to both halves of the signal and to keep left and right from sharing silicon.

In DSD mode the usual division of labour shifts. The heavy mathematics happens upstream, in the AK4137, and the AK4452s are left to filter the high-rate stream into analogue. Lindemann's stated aim is a more analogue, transparent sound. If the difference shows, the likeliest places to look are the start of a plucked string and the last second of a piano chord, since the choice of path changes how ultrasonic noise is shaped and filtered. It is unlikely to rewrite the tonal balance of a recording. Because the choice is the user's, each owner can test the proposition with familiar material at matched volume, which is how it ought to be tested.

The published numbers give that experiment a respectable footing. PCM is accepted to 384 kHz at 24 bits, although one review lists 32. DSD runs from 64 to 256. Dynamic range is given as above 120 dB. Total harmonic distortion plus noise appears as below 0.001% in the review and early specification, and below 0.003% on the official page for the later Network II, so the two should not be read as one measurement. The original's line output is 2.0 V at full scale, through stereo RCA sockets with a 100 ohm output impedance, low enough to drive ordinary preamplifier inputs and domestic cable lengths without strain.

None of this says how the DSD mode sounds. It does suggest that the platform beneath is quiet enough for the choice to be an interesting one.

<!-- cut -->

## The Clock and the Ten Microvolts

A converter has two questions to answer: how large, and when. Word length addresses the first. The clock governs the second, and a 1-bit stream, whose whole meaning lies in the succession of its pulses, leaves a poor clock nowhere to hide. Lindemann's answer is an ultra-low-jitter MEMS FemtoClock, an oscillator built around a micro-mechanical resonator, to which all digital files are re-synchronised. Whatever irregularity the data collects on its way through a router, a cable or a radio link, the intention is that it reaches the converters keeping the Limetree's own time.

The claim comes without a jitter figure, so a buyer should read it as a design priority and let the ears settle the rest. Where clocking is done well, its effects are usually described in terms of placement and decay: a voice holding one position between the loudspeakers, a cymbal thinning evenly into silence without turning grainy. These are the things to listen for at an audition, and they depend as much on the loudspeakers and the room as on the box.

Power receives the same attention. The supply is an external 5 V DC wall-wart of a type described as "medical grade", followed by onboard filtering and dedicated regulators that Lindemann says hold ripple below 10 µV. Ten millionths of a volt, set against a 2 V output, is a ratio of one to two hundred thousand. Supply ripple does not pass straight to the output, so this is no noise specification, but it shows where the designers spent their care. Moving the mains conversion outside the chassis also keeps its electrical disturbance at a distance from the converters.

The draw is small: 0.1 W in standby and 3.5 W in operation, with a maximum of 11 to 12 W. So modest an appetite invites an obvious experiment, and owners have tried it. Some report better sound with an outboard linear supply such as a Farad, while others remain content with the stock adapter. Both positions are tenable. The regulators on board exist to make the unit less dependent on what feeds it, and a listener tempted by an upgrade would be wise to arrange a return period and compare blind, with a friend doing the plugging.

![The working side: rear panel of a later version, with two RCA outputs, WPS button, WLAN antenna connector, USB and LAN ports and 5 V DC inlet](../../assets/photos/fade-lindemann-limetree-network-3.webp)

*The working side: rear panel of a later version, with two RCA outputs, WPS button, WLAN antenna connector, USB and LAN ports and 5 V DC inlet. Photo: Lindemann.*

Around the back, the chassis is nearly all socket. Ethernet runs at 100 Mbit/s, ample for stereo files even at the highest rates accepted here. Dual-band Wi-Fi reaches 802.11ac, Bluetooth 4.2 carries A2DP, and there is a USB 2.0 host port. TIDAL, Qobuz, Spotify Connect, Deezer, HighResAudio, internet radio and podcasts are provided for, playback is gapless, and the unit is Roon Ready.

## What 107 Millimetres Leaves Out

The dimensions explain much of what is missing. The Limetree Network measures 107 mm wide, 40 mm high and 107 mm deep, and weighs 300 g. It appeared around 2019 in the Limetree series that marked Lindemann's 25th anniversary, at €895. At that size and price, every socket and control has to argue for its place.

A digital output lost the argument. The Network is a streamer with its own converter, and it cannot feed another one. Anyone wishing to keep an external DAC has to choose its sibling, the Limetree Bridge, which exists for that purpose. The distinction matters particularly in Naim households, where owners of NDS and ND555 systems have used the Bridge to add current streaming services. The Network cannot do that job.

A physical remote also went. On the original, control belongs to the app. Owners have found it intuitive, but a telephone is a slow instrument for pausing music when the doorbell rings, and the reviewer at LowBeats found the arrangement inconvenient for just that kind of quick interruption. The app has drawn other complaints: a reviewer noted that the iPad version ran only in landscape and did not adapt its layout, and one owner missed a sleep timer.

Volume, too, is set in the app, using the converter chips' internal control. At maximum that control is bypassed, which on paper gives a fixed line output for a system with its own preamplifier. One owner nonetheless could not find a way to defeat the app's volume stage, and it complicated life with his existing preamp. A prospective buyer in that position should ask a dealer to demonstrate the setting.

![Leaf on the lid: a later version of the Limetree Network, seen with its black antenna at left, red power switch, green SR indicator and DSD indicator](../../assets/photos/fade-lindemann-limetree-network-2.webp)

*Leaf on the lid: a later version of the Limetree Network, seen with its black antenna at left, red power switch, green SR indicator and DSD indicator. Photo: Lindemann.*

A 3.5 mm socket serves headphones, with a recommended load of 16 to 200 ohms on the original. Owners of high-impedance studio models, some of which sit above that ceiling, should check before assuming a match.

Reports of reliability are few and need sorting by model. One Network owner found the first setup slow and stubborn, after which the connection proved rock solid. An owner of the Bridge reported that it sometimes failed to boot properly and needed its power cycled.

The later Network II answers several of the omissions. It moves to an ES9038 Sabre converter of the Hyperstream2 generation, keeps a MEMS femto clock, adds an infrared remote, and replaces the chip-internal volume with analogue control through a precision resistor network. Line and headphone outputs can be adjusted independently, the recommended headphone range widens to 16 to 300 ohms, line output rises to 2.2 V, and an external CD-ROM drive can be connected over USB. Its USB port is rated at 1 A where the original offered 1.5 A, a detail to check before hanging a bus-powered drive from it. This is a different conversion design, and impressions of one model should not be transferred wholesale to the other.

## Owners' Comparisons, and Who Should Walk Past

The Bluesound Node 2 is the yardstick owners reached for. One described the Limetree as a major upgrade on his. Another, writing of the Network II, called it superior in every way.

A third account is more instructive. This owner first judged the bass lean beside his Node 2, then decided he had been harsh, because he had really been measuring the newcomer against his main system. The lesson applies well beyond this box. A comparison is only as good as its controls: same amplifier, same loudspeakers, same position, levels matched within a fraction of a decibel. When two sources differ in output voltage, the louder will tend to sound fuller, and a verdict about bass may turn out to be a verdict about gain.

Against Raspberry Pi streamers, a reviewer found the Limetree clearly better sounding than the typical example. Its separate converters per channel, local clock and filtered supply offer plausible reasons, though Pi builds vary too widely for one verdict to cover them all. Higher up, a reviewer judged that the Bridge could not match a Melco N10, while performing brilliantly for its price.

![Ribbed flank and gold-coloured antenna connector: a later version of the Limetree Network in close view](../../assets/photos/fade-lindemann-limetree-network-4.webp)

*Ribbed flank and gold-coloured antenna connector: a later version of the Limetree Network in close view. Photo: Lindemann.*

The Naim comparisons turn on character, and since they centre on the Bridge they say more about the family than about this model. One owner heard the Limetree as more open and bigger in scale than the NDS, yet possibly more "Hi-Fi", where the Naim was darker and more of a piece. Those are two different priorities. A lighter, more spacious balance can reveal the width of a recorded hall; a darker one can give voices and lower strings more weight, and ask less of the listener over a long evening. Another owner, running the Bridge into a Marantz SA12SE's converter, found the result softer and warmer than the ND555's DAC. With the Bridge, the downstream converter shares authorship of the sound.

For the Network itself, the fondest report also comes from a Naim owner. Through a NAC42 preamplifier and NAP110 power amplifier driving ATC SCM11 loudspeakers, he called its sound "sweet" and the pairing beautiful. The word suggests an upper register free of hardness, a virtue that steel strings and closely recorded sopranos would soon confirm or deny. One system cannot establish a rule, but it suggests where to begin an audition.

Some readers should walk past. Those who own an external DAC they intend to keep need the Bridge. Those whose preamplifier must receive a fixed signal should confirm the volume behaviour before paying. Those who expect to pick up a handset should look to the Network II or, far higher in price, to something like the Linn Selekt DSM.

For the listener with an integrated amplifier, a spare line input and a streaming subscription, the question is narrower and more interesting. Play one well-known track in PCM. Play it again as a single bit. Keep whichever lets the last note finish in the way you believe it was recorded, and notice, while choosing, how much of that belief is your own.
