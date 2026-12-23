---
title: "The Totaldac d1-direct Leaves Something Out"
seoTitle: "Totaldac d1-direct review: owners' reports and price"
brand: "totaldac"
kind: "review"
layout: "noir"
ending: "brief"
next: "cards"
tier: "high"
category: "digital"
product: "Totaldac d1-direct"
dek: "A ladder converter that leaves out the output stage and connects its resistors almost straight to you."
summary: "Most converters end with a small amplifier. The d1-direct ends with its resistors."
date: "2026-08-06"
updated: "2026-12-23"
readMinutes: 9
price: "€19,000"
type: "Reference DAC"
pros: ["Transparent, natural and three-dimensional", "One owner heard gains in every respect"]
cons: ["Weaker dynamics than the seven", "Less flexible with partners"]
pull: "The d1-direct is described as the more transparent, natural, agile and three-dimensional of the two."
sources: [{"label": "totaldac.com: d1 switch haute fidelite", "url": "https://www.totaldac.com/fichiers/d1-switch_haute_fidelite.pdf"}, {"label": "totaldac.com: Amp 1 test haute fidelite", "url": "http://totaldac.com/fichiers/Amp-1_test_haute_fidelite.pdf"}, {"label": "monoandstereo.com", "url": "https://www.monoandstereo.com/?p=9076"}, {"label": "6moons: audioreview articles", "url": "https://6moons.com/audioreview_articles/taiko/4/"}, {"label": "monoandstereo.com", "url": "https://www.monoandstereo.com/?cat=27&paged=2"}, {"label": "What's Best Forum: the first totaldac d1 twelve mk2 dac in hong kong", "url": "https://www.whatsbestforum.com/threads/the-first-totaldac-d1-twelve-mk2-dac-in-hong-kong.26402/page-9#post-606068"}, {"label": "Audiogon: totaldac d1 direct dac da converters", "url": "https://www.audiogon.com/listings/lisbb475-totaldac-d1-direct-dac-da-converters"}, {"label": "Audiogon: top notch integrated vs dac direct into stereo amp", "url": "https://forum.audiogon.com/discussions/top-notch-integrated-vs-dac-direct-into-stereo-amp/by_member?username=thieliste"}, {"label": "Naim Audio Community: nd555 technical relevance", "url": "https://community.naimaudio.com/t/nd555-technical-relevance/22611/43"}, {"label": "hificlub.co.kr", "url": "https://www.hificlub.co.kr/review/?q=YToyOntzOjEyOiJrZXl3b3JkX3R5cGUiO3M6MzoiYWxsIjtzOjQ6InBhZ2UiO2k6Mzt9&bmode=view&idx=162958924&t=board&category=r8S6020N30"}, {"label": "audioexposeoul.co.kr: 5cdd9f22 8972 4892 9ae1 ad5f39a7c37a", "url": "https://www.audioexposeoul.co.kr/group/chamgajepumsogae/discussion/5cdd9f22-8972-4892-9ae1-ad5f39a7c37a"}]
image: {"src": "../../assets/photos/fade-totaldac-d1-direct-1.webp", "alt": "Black case, brushed lid and a lit display reading INPUT4 USB, with a small companion box and its orange LED to the left.", "fit": "cover", "tone": "graphite", "credit": "soundstageaustralia.com"}
thumb: {"src": "../../assets/photos/fade-totaldac-d1-direct-1.webp", "alt": "Black case, brushed lid and a lit display reading INPUT4 USB, with a small companion box and its orange LED to the left.", "fit": "cover", "tone": "graphite"}
pen: "The Bench"
---

Most converters end with a small amplifier. The d1-direct ends with its resistors. Totaldac has taken the premise of a serious one-box, non-oversampling ladder DAC and removed the active output stage altogether, so the signal leaves the resistor network, passes through an offset-cancellation system and filtering, meets no transistor or tube, and arrives at the sockets at 1.6 volts, unbalanced.

Its sibling, the d1-seven, keeps the stage. Transistors drive its outputs to 3.2 volts on RCA and 6.4 volts on balanced XLR, and it will get along with almost anything. The seven is the more accommodating machine. The direct is the more pointed one.

Vincent Brient, Totaldac's designer, says the difference resembles that between the unbuffered and buffered outputs of the d1-twelve mk2, the company's three-box flagship. A buffer is a practical thing. It presents a sturdy face to whatever follows and relieves the source circuit of the work of driving it. It is also one more set of active devices through which the signal must pass. The twelve mk2 lets its owner have the argument both ways. The one-box buyer has to choose a side.

## The Stage That Isn't There

The d1-direct costs 19,000 euros in Europe including VAT, or 17,450 euros excluding VAT elsewhere. It sits directly below the d1-twelve and is the only one-box Totaldac with direct outputs from its R2R ladders. Brient intended it, from the outset, to share with the seven the position of best-sounding one-box model in the range.

The ladders are discrete, assembled from 288 Vishay VAR Bulk Metal Foil resistors of 0.01 percent tolerance. In an R2R converter, resistor values determine how accurately each step of the digital word becomes voltage, so the precision is functional rather than ornamental. Convention would then have an active stage take that voltage, buffer or amplify it, and hand it on. Here, what follows the ladder is deliberately brief: cancellation of DC offset, and a filter.

The argument for this is easy to state. Every active stage has its own transfer behaviour, its own noise and its own dependence on a supply. Delete it and those contributions go with it.

The argument against is equally plain. An active stage does work: it supplies drive, often gain, and it isolates the converter from the input of the next component. Remove it and those duties do not evaporate. They fall to the ladder, to the cable and to whatever is plugged in at the far end. Totaldac publishes no output impedance figure for this model, so anyone planning long cables or a low-impedance load should settle the question with the maker or dealer first.

The converter does not oversample. That choice avoids the interpolation filtering of conventional digital playback, but it carries a known penalty. A non-oversampling output follows a sin(x)/x curve that droops towards the top of the band; in theory, at a 44.1 kHz sampling rate, the loss is a little over 3 dB at 20 kHz. On a cymbal or a bowed violin, that is enough to take some light off the upper harmonics. Brient's remedy is a short FIR filter which, according to the manufacturer, flattens the response to 20 kHz without resorting to oversampling. It can be switched in or out from the remote, a sensible concession. A bright recording may be happier with the droop left alone.

Timing receives equally direct treatment. An embedded custom clock works with a FIFO buffer holding roughly 10 milliseconds of audio, separating the outgoing stream from the jitter of the source. The stated aim was independence from any particular digital source, computer or operating system. Owners have not taken that as a reason to stop experimenting upstream.

Volume is set digitally, at 69-bit precision inside the FPGA, on all inputs, with an OLED display to report it. In this DAC the feature has consequences. A converter with its own level control invites connection straight to a power amplifier, omitting a second active component after omitting the first. Forum contributors have discussed exactly that with Gryphon's Antileon Evo and Mephisto, and one calls the idea of a Totaldac and an Antileon together promising. The promise depends on arithmetic: 1.6 volts must be enough to drive the chosen amplifier as loudly as the room and loudspeakers require.

<!-- cut -->

The inputs are asynchronous XMOS USB up to 192 kHz, optical, RCA and AES/EBU, with coaxial BNC as an option. PCM is accepted from 44.1 to 192 kHz at 16 to 24 bits; DSD, carried as DoP, costs extra, as does an internal RoonReady streamer. Power comes from a separate box, with discrete regulators for the audio sections, and consumption is a modest 14 watts, or 18 with the streamer. The main enclosure combines aluminium and PMMA with a massive pure copper anti-vibration plate. It measures 360 mm wide, 290 mm deep and 110 mm high, while the supply needs a space 122 mm wide and 180 mm deep. The listed weight is 7 kg.

![The brushed black top carries the Totaldac name in yellow; the matching display shows the selected input and a level bar.](../../assets/photos/fade-totaldac-d1-direct-2.webp)

*The brushed black top carries the Totaldac name in yellow; the matching display shows the selected input and a level bar. Photo: soundstageaustralia.com.*

## What the Seven Keeps

A deletion is best judged against the version that declined to make it, and the reported balance between these siblings is unusually clear. The d1-direct is described as the more transparent, natural, agile and three-dimensional of the two. The d1-seven is credited with stronger macro-dynamics and wider compatibility.

Those attributes follow the topology closely enough to be read as design consequences. With no transistor stage between ladder and socket, there is less circuitry to lay its own colour over an instrument's, or to blur the low-level reverberation by which a listener judges how far back a player sits. That is the case for the direct's transparency and depth. The seven's active stage and higher voltage offer a firmer hand on the following input, a plausible explanation for the greater force it is said to bring when an orchestra moves from quiet to full cry. Neither converter wins both columns.

The voltage gap is substantial. Against the seven's 3.2-volt RCA output, the direct's 1.6 volts is 6 dB lower. Against the 6.4-volt balanced output, the difference is 12 dB. One Korean reviewer met the practical result at the preamplifier's volume control, which had to travel from about ten o'clock to twelve. Mono and Stereo, for its part, judged the direct less versatile than the seven. Both observations describe the same design decision from different chairs.

In many systems the lower output may be accommodated without fuss. One Naim user considering the d1-direct for a 552 preamplifier, in a discussion that also took in the Chord Dave with Upscaler and the Naim ND555, put the question to Totaldac and was told that 1.6 volts would present no gain problem. That is a useful answer for that preamplifier. It should not be stretched to cover every component with an RCA input.

The rear panel also asks to be read carefully. It has XLR sockets as well as RCAs, but they carry the same unbalanced signal: a choice of connector, with no balanced output behind it. The Korean distributor has pointed out the commercial awkwardness. Almost all local enthusiasts run XLR, and those wanting a balanced configuration from the d1-direct must buy two d1-drivers. The omitted stage can return, it seems, in duplicate.

![Round the back: XLR and RCA outputs, a row of digital inputs, network and USB ports, and the d1-direct DAC legend.](../../assets/photos/fade-totaldac-d1-direct-3.webp)

*Round the back: XLR and RCA outputs, a row of digital inputs, network and USB ports, and the d1-direct DAC legend. Photo: soundstageaustralia.com.*

## The Boxes That Return

As supplied, this is a one-box DAC with an outboard power supply. In enthusiastic ownership it has a tendency to reproduce.

The d1-driver is the most logical offspring. It offers either 0 or 10 dB of gain; at the higher setting, a 1.6-volt signal becomes roughly 5 volts. Brient says that adding it to any DAC improves control across the frequency range, with better bass, dynamics, presence and depth, and no loss of transparency. One forum member calls its partnership with the d1-direct amazing.

Yet the designer also says the driver is really intended for a converter without an active output stage, a qualification borne out by the owner who tried it between a d1-seven and a Dartzeel NHB 108 amplifier and found the results more mixed. With the d1-direct, the logic is sound. The job removed from inside the chassis is assigned to a separate component, to be hired when the system calls for it.

Other additions go before the converter. Owners report that a Totaldac d1-reclocker, or the combined d1-server and reclocker, feeding the AES/EBU input brings the direct much closer to the d1-twelve. This may seem curious in a DAC that already has a FIFO and its own clock. The buffer is designed to reduce dependence on source timing; it cannot oblige every source to sound identical to every owner. The same thinking favours the external d1-streamer over the internal board, because the external unit includes Totaldac's reclocker. The tidier solution loses.

Further along lie an optional live-power supply, a dedicated supply for the streamer and, for chains built around the d1-server's cubox, the Gigafilter, which Brient recommends for cleaning up its USB output. One listener heard an improvement, in a short session, from CMS2 1.0 footers placed under both the d1-direct and an xp-22 preamplifier. That is a narrow observation, best kept narrow.

Source choice can be more ambitious still. The distributor and several reviewers name Taiko Audio's SGM Extreme server with the d1-direct as one of the best combinations available. It also changes the nature of the purchase: the converter ceases to be the main event and becomes one half of a digital front end.

Why should so plain a circuit attract so many accessories? The d1-direct is often described as ruthless towards source material, and that is reasonably seen as the other face of its construction. With no output stage adding character or cushioning its connection to the next component, it offers little cover for a hard recording or an ill-judged upstream chain. If it can separate the wood of a cello from the hall around it, it can also show where an engineer pushed the vocal too hot.

Brient himself says that the d1-tube is easier to use, and that attention to networking, mains filtering, reclocking and cables is less compulsory with it. This is candid guidance from a man who sells both. The direct can ask for time as well as money. A driver, a reclocker and a better power arrangement may each be justified, but none should be bought merely to complete the set. Establish first what the bare converter does in the existing system. Then identify what, if anything, is missing.

## Where It Sits Now

Within the range, Brient places the d1-direct in another league from the d1-six. It is said to share much of the d1-twelve mk2's transparency and to come close when assisted by a reclocker, while the twelve remains the house reference. That "close" cuts two ways. An important part of the flagship idea survives in one box; the three-box execution still buys something further.

Outside the family, a Korean reviewer recalled Simaudio's 780D as close in texture, resolution, separation and dimensionality, but different in the subtlety of its dynamics. Recollection is a softer instrument than a side-by-side comparison. Even so, it places the direct among serious alternatives and suggests where to listen for the distinction: in the small changes of pressure within a phrase, more than in the detail or the staging.

The harder comparison comes from Totaldac's own catalogue. The newer one-box d1-triunity is considered superior overall by owners and by its designer, and the output stage is not regarded as the first difference between them. One owner who made the move reported that the newer model improved everything, velocity, dynamics and separation included. Anyone tempted to treat deletion as the whole of design should pause there.

None of this makes the d1-direct incoherent. It suits a buyer who wants the ladder exposed, whose system can live with 1.6 unbalanced volts, and who accepts that further refinement may arrive in separate enclosures. Someone who needs balanced outputs or broad compatibility has a clear reason to look at the seven.

What lingers is the awkward honesty of the idea. An output stage is easy to dismiss as clutter until it is gone, and then the preamplifier, the cable, the source and the recording must each answer for themselves. Totaldac took one component out of the box. The rest of the system has to decide how much it was relying on it.
