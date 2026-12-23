---
title: "Two Chips, Three Russian Triodes and One Relay Click"
seoTitle: "Abbingdon Music Research DP-777 review: owners' reports and price"
brand: "abbingdon-music-research"
kind: "review"
layout: "split"
ending: "checklist"
next: "price"
tier: "high"
category: "digital"
product: "Abbingdon Music Research DP-777"
dek: "An old multibit chip, a new one, and a relay that tells you which is at work."
summary: "AMR's DP-777 is a $4,995 valve converter and preamplifier that sends CD-rate files to one chip and high-resolution files to another. Listeners hear ease and a natural midrange; some call it too polite. It suits a digital library of mostly CDs and an amplifier with no strong opinions."
date: "2026-10-01"
updated: "2026-12-23"
readMinutes: 9
price: "$4,995 / US, Stereophile"
priceUsd: 4995
type: "Reference DAC"
pros: ["Fluid, natural midrange", "Valve output stage with no op-amps", "Its own volume control can drive a power amplifier"]
cons: ["High output impedance, rising sharply in the bass", "The stock valves drew criticism", "Some owners report firmware trouble and repairs"]
pull: "There are no op-amps and no solid-state devices in the analogue section."
sources: [{"label": "Stereophile: DP-777 review", "url": "https://www.stereophile.com/content/abbingdon-music-research-dp-777-da-processor"}, {"label": "Stereophile: DP-777 specifications", "url": "https://stereophile.com/content/abbingdon-music-research-dp-777-da-processor-specifications"}, {"label": "Hifisentralen (Norway): AMR thread", "url": "https://www.hifisentralen.no/forumet/threads/amr-abbingdon-music-research.79870/page-3#post-3539762"}, {"label": "Audiogon: DP-777 tubes", "url": "https://forum.audiogon.com/discussions/amr-dpp-777-dac-tubes"}, {"label": "Head-Fi: DP-777 thread", "url": "https://www.head-fi.org/threads/abbingdon-music-research-dp-777-thread.681706/page-5"}, {"label": "Audiogon: DP-777, listing", "url": "https://www.audiogon.com/listings/da-converters-abbingdon-music-research-dp-777-2018-01-05-digital"}, {"label": "UsedPrice: DP-777", "url": "https://www.usedprice.com/items/audio/amr-audio/yamaha-electronics-usa/dp777-716022.html"}, {"label": "English Sound (Ukraine): DP-777", "url": "https://englishsound.com.ua/cat/360/3042.html"}]
image: {"src": "../../assets/photos/fade-abbingdon-music-research-dp-777-shelf.webp", "alt": "The fascia says \"Digital Processor\"; the volume control inside hints at the preamplifier sharing the address.", "fit": "cover", "tone": "graphite", "credit": "audio-at-home.com"}
thumb: {"src": "../../assets/photos/fade-abbingdon-music-research-dp-777-shelf.webp", "alt": "The fascia says \"Digital Processor\"; the volume control inside hints at the preamplifier sharing the address.", "fit": "cover", "tone": "graphite"}
pen: "The Column"
---

Begin at the power amplifier, because the Abbingdon Music Research DP-777 has already made plans for it. This D/A converter sets its own level, through a 71-step resistively matrixed network that AMR calls the Analogue Volume Control, and there is no digital attenuation anywhere behind it. Whatever comes next can accept that decision or overrule it with a gain stage and a potentiometer of its own. AMR notes that partnering the DP-777 with its AM-77 or AM-777 in Power Amplifier mode makes the signal path shorter. The remark is modest, but it amounts to a design brief: here is the front half of a system, and someone must supply the back. At $4,995, it was aimed at the listener who owns far more CDs than high-resolution files.

One owner supplied it with an Audio Note P2 SE Signature, and reported that the pairing worked brilliantly.

Does the DAC depend on such a partner, or merely reward it?

## The Sorting Office

The DP-777 arrived in 2012 as part of AMR's 777 series, at a US price of $4995, from the high-end sister company of iFi Audio. It was meant to answer the charge that digital replay sounds sterile, and its method began with a refusal to treat all digital files as the same kind of thing.

Inside is a board AMR names the Gemini Digital Engine, which carries two separate converter chips. A Wolfson 32-bit device takes high-resolution material. A Philips UDA1305 receives Red Book and CD-derived signals. AMR's own software chooses between them, without any instruction from the listener. Original sampling rates and word lengths are preserved, so a 44.1kHz file is not dressed up as something larger before it reaches a converter, and a 176.4kHz file is not cut down to suit one. Supported rates are 44.1, 48, 88.2, 96, 176.4 and 192kHz, with word lengths up to 32 bits.

The reasoning is easy to follow. A converter chosen for its behaviour with high-resolution files may not be the one a designer would pick for a wall of CDs, and AMR's answer was to stop choosing. The price of that answer is a second signal route to engineer, and a layer of software that must sort correctly every time.

Timing falls to what the company calls Zero-Jitter Mode, in which a high-capacity memory module is used to match the incoming clock dynamically, to a stated accuracy of 0.001Hz. Computer users have a separate door: an asynchronous, XMOS-based USB input supporting USB Audio Class 2, which puts the DAC in charge of the pace at which data arrives. One satisfied report describes a SOtM USB card in a home-built Intel server, running JRiver in kernel streaming mode.

Acquiring a digital signal has an audible side, however. A relay clicks when the DP-777 locks on. Owners notice it particularly when changing sources or skipping between tracks on Spotify, and one has found that the first second of a track can go missing. For a song that starts cold on a voice, that second matters. A Squeezebox Touch running Roon, by contrast, has been reported to work with no relay clicks at all, so the source evidently has a say. Anyone whose evenings consist of hopping from song to song should try their own before committing. Anyone who plays albums through may meet the relay far less often.

![The DP-777: five copper-ringed knobs, and a blue display announcing Zero Jitter](../../assets/photos/cut-abbingdon-music-research-dp-777-front.webp)

*The DP-777: five copper-ringed knobs, and a blue display announcing Zero Jitter. Photo: Abbingdon Music Research (AMR).*

<!-- cut -->

## Squarewaves Are Analogue Too

AMR's most provocative idea concerns the cable before the converter. An S/PDIF signal carries digital information, but it travels as a voltage that rises and falls, and a voltage is subject to all the ordinary misfortunes of electronics. The company therefore treats the transmission as an analogue protocol. On two of the digital inputs it places a Russian 6H11P dual-triode, there to amplify the incoming squarewave and keep its shape clean. A valve employed as doorman to a digital receiver is an unusual sight. It is also a consistent one, coming from designers who did not believe that analogue problems wait politely until after conversion.

Past the converters, two Russian 6H1n-EV dual-triodes form the output stage. In each channel, one half of a tube provides gain and the other serves as a buffer. There are no op-amps and no solid-state devices in the analogue section. The concept is identical to that of AMR's CD-77, so the DP-777 takes up an output architecture the company had already committed to in a disc player.

Around those triodes the construction is specific. Copper-foil shields wrap the tubes, polymer damping rings address their tendency to respond to vibration, and custom silver-mica film capacitors are fitted. Power comes by way of custom-wound EI transformers, rated at 32VA for the digital side and 40VA for the analogue, supported by Schottky diodes, an electronic inductor and what AMR describes as virtual battery filtering. The division of transformers is the plainest part of that list and the most sensible. It gives the busy switching of the digital circuits their own source, apart from the stage that must carry the last faint seconds of a piano note.

The case is extruded aluminium with internal braces, and Perspex windows let you look in on the parts. It measures 450 by 120 by 370mm and weighs 11.5kg. Owners call it bulky, and it is a component to site once and leave.

The numbers deserve to be read without euphemism. AMR specifies 20Hz to 20kHz within +0.0/-0.5dB, a signal-to-noise ratio above 100dB A-weighted, channel separation and dynamic range each above 90dB, maximum output above 2V, and harmonic distortion of 0.3%. That last figure is high by the standard of solid-state converters, where far smaller numbers are routine. A valve output stage is the likeliest reason, and AMR prints the result without apology. Distortion at this level can plausibly thicken a cello's lower strings or take some of the glare off a closely recorded trumpet, depending on which harmonics dominate and how they shift with level. Buyers who choose converters by the decimal places will choose another one.

## The Preamplifier Question

Two line-level RCA inputs sit alongside the digital ones, which comprise two S/PDIF connections on coaxial or TosLink, two more on XLR or BNC, and the USB port. There is one output on RCA and one on XLR. The XLR output is single-ended, something to know before planning a balanced system around it.

![The Signature Edition from behind, with XLR and RCA outputs, BNC among the digital inputs, USB and an IEC mains socket](../../assets/photos/fade-abbingdon-music-research-dp-777-rear.webp)

*The Signature Edition from behind, with XLR and RCA outputs, BNC among the digital inputs, USB and an IEC mains socket. Photo: 6moons.com.*

The line stage offers those analogue inputs zero voltage gain. A healthy line-level source loses nothing it needs. A phono stage with modest output will find no help here, and the volume control may run out of steps before the listener has enough level.

One owner has nonetheless used the DP-777 as a preamplifier precisely for what it adds, placing it after DACs based on the Sabre 9018 chip. The reported gains were a more fluid, natural midrange and a stronger sense of stage. AMR's own converters play no part in that signal, which makes the analogue circuitry the obvious place to look for an explanation. It also suggests that much of what people recognise as the DP-777's voice belongs to its valves rather than its chips.

Loads appear less troublesome than one might fear. A Cyrus power amplifier with a low input impedance has been reported to work without issue, though *Stereophile* measured an output impedance of 245 ohms through the midrange and treble, rising to about 3,000 ohms at 20Hz. Into a low input impedance that will thin the bass, so anyone with a similarly demanding amplifier should test the combination first. A Burson Timekeeper with KEF LS50s has been named as a compatible pairing, and one owner recalls with affection a chain that ran to Electrocompaniet AW180s and Spendor SP100r2 loudspeakers. The owner of the Audio Note P2 SE Signature also used the DP-777 as a preamplifier into an Audio Note P3 Tonmeister. Two different amplifiers, then, and the same converter setting the level for both.

Integration with other preamplification can be fussier. Feeding the bypass input of a Teac AI-3000 by RCA, one owner heard a click in a single channel when switching inputs. It was absent when the Teac was connected as an integrated amplifier, by RCA or XLR.

There are sterner accounts. An owner who relied on the volume and Volume+ preamp control described much firmware trouble, along with electronic-component problems. He kept the unit until 2016. Another received a DP-777 with a right-channel imbalance straight from the box, and it needed repair. Two stories do not establish a rate of failure, but they do argue for hearing each channel, and working the volume control through its full range, before money changes hands. This applies doubly to a used example.

A smaller irritation follows any power cut. The unit switches itself on when the mains returns, even if it had been in standby, and so trades a draw of under 1W for one of up to 60W while nobody is listening. The owner who reported it was annoyed, and one sees why.

## Polite, Veiled or at Ease

The case against the DP-777's sound is consistent enough to take seriously. A second-hand account holds that the original model with the Quad Core Upgrade was apparently a touch too polite, short of some dynamics and of extension at both frequency extremes beside rivals at the price. One owner heard it as slightly veiled or recessed. The published response is down by no more than half a decibel at the edges of the audible band, so the specification alone does not explain the complaint. *Stereophile*'s test adds a caution for anyone comparing the two chips: the high-resolution mode plays 1.2dB louder. These may be two reactions to one trait. What one listener hears as ease, another hears as a singer who has taken a step back from the microphone.

The Special Edition upgrade appears to speak to some of this. It has been described as smoother, with better-defined bass and more midrange bandwidth, and as sounding less compressed than the standard version. A Signature Edition also exists. Prospective buyers should establish exactly which they are being offered, since SE availability and pricing differed confusingly between regions, and some owners were unsure whether a given upgrade was official or a distributor's modification.

Valves invite their own argument. One owner considered the stock tubes poor and called NOS E88CC replacements a clear upgrade. Another, who fitted new equivalents of the stock type, heard little or no change. The experiments were different, so both reports can be true. Anyone tempted by a different tube type should first confirm with a competent technician that it is electrically suitable for this circuit.

Comparisons sharpen the character. PS Audio's DirectStream DAC has been described as very clean and resolving, but of a different temperament from the AMR's non-oversampling, multibit-and-valve approach. The Aqua La Scala MKII has been judged broadly comparable in overall refinement, with the AMR holding the practical advantage of its preamplifier. One owner placed even the standard DP-777 above a long roster of converters in the same system, including the Theta Va, the Yggdrasil and the Holo L3.

And there is the listener with a GS-X MkII headphone amplifier and HD800 headphones, who set the DP-777 against the MSB Analogue DAC and preferred the AMR. It is one preference in one chain, but it matters here, because that chain contains no Audio Note amplifier and no loudspeakers at all. So the DP-777 does not depend on one particular partner. What it seems to need is a partner without strong opinions of its own.

That is an awkward thing to ask of an amplifier, and an honest thing for a converter to require. AMR built a machine that gives each kind of file its own chip, puts a valve on guard at the digital door, prints a distortion figure others would bury, and then hands everything to a stranger. The click of the relay marks the moment it recognises what it has been given. Whether the amplifier on the other end of the cable will do the same is left to you.
