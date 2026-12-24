---
title: "Against the Computer Inside the Music Server"
seoTitle: "Core Audio DAIDO REFERENCE review: owners' reports and price"
brand: "core-audio"
kind: "review"
layout: "classic"
ending: "balance"
next: "cards"
tier: "high"
category: "digital"
product: "Core Audio DAIDO REFERENCE"
dek: "A three-storey music server built to keep its own computer quiet."
summary: "The DAIDO Reference runs Windows 11. Core Audio has built a 34kg, three-storey aluminium enclosure around that fact, and most of the engineering inside is there to keep it from reaching the outputs."
date: "2026-04-25"
updated: "2026-12-23"
readMinutes: 9
price: "€34,000 / about $37,000"
priceUsd: 37000
type: "Music Server"
pros: ["Separate supplies for every stage", "Three voicings to choose from"]
cons: ["Needs 230-volt mains", "€20,000 more than the simpler model"]
pull: "RAM is still hardware, the processor still works, and the data must still cross a controller to reach the outside world."
sources: [{"label": "coreaudio.eu: daido reference hun", "url": "https://www.coreaudio.eu/daido-reference-hun/"}, {"label": "coreaudio.eu: copy of daido reference eng", "url": "https://www.coreaudio.eu/en1/copy-of-daido-reference-eng/"}, {"label": "coreaudio.eu: daido reference eng", "url": "https://www.coreaudio.eu/en1/daido-reference-eng/"}, {"label": "Stereophile: tubes and horns and rapture nat core odeon ps audio plus more", "url": "https://stereophile.com/content/tubes-and-horns-and-rapture-nat-core-odeon-ps-audio-plus-more"}, {"label": "shop.highend-audiopc.com: core audio daido reference music server", "url": "https://shop.highend-audiopc.com/products/core-audio-daido-reference-music-server?pr_prod_strat=e5_desc&pr_rec_id=bb2749232&pr_rec_pid=4464135143514&pr_ref_pid=4464132325466&pr_seq=uniform"}, {"label": "avlounge.in", "url": "https://avlounge.in/brand/coreaudio/streamers/daido"}]
image: {"src": "../../assets/photos/fade-core-audio-daido-reference-1.webp", "alt": "Rear panel of the DAIDO Reference in silver: USB, network, 10MHz reference and HDMI connections with purple RCA-style outputs, and the IEC mains inlet centred below", "fit": "cover", "tone": "graphite", "credit": "Core Audio"}
thumb: {"src": "../../assets/photos/fade-core-audio-daido-reference-1.webp", "alt": "Rear panel of the DAIDO Reference in silver: USB, network, 10MHz reference and HDMI connections with purple RCA-style outputs, and the IEC mains inlet centred below", "fit": "cover", "tone": "graphite"}
pen: "Crossfire"
---

The DAIDO Reference runs Windows 11. Core Audio has built a 34kg, three-storey aluminium enclosure around that fact, and most of the engineering inside is there to keep it from reaching the outputs.

The difficulty is an old one. A general-purpose motherboard is made to run whatever it is handed. It schedules, polls, refreshes a display and answers its drives, and somewhere in the middle of this traffic, sharing the same metal and much of the same current, sit the sockets that must hand a converter its data on time. Music is a light load for such a machine. The trouble is the company it keeps.

Core Audio took up the problem with the DAIDO Premium of 2024. The Reference followed in 2025 as the first and senior member of a new series, and by the maker's account it revisits nearly every element: the power supplies, the master clock, the card that carries the audio connections, the storage. Show reports put the price at around €34,000, or roughly $37,000.

## Three Supplies, Fourteen Rails

Start with the power, since the designers evidently did.

There are three linear supplies. The first is Core Audio's V2.0 analogue unit: seven rails, 250,000µF of Nichicon audio-grade capacitors, ultra-low-noise regulator ICs, ATX-standard connectors and an analogue circuit to manage ATX start-up. That last item is less trivial than it sounds. A computer motherboard expects a particular sequence of voltages and signals before it agrees to wake, and here the sequence is provided without handing the job to an ordinary switching supply.

The second is the V1.2 SuperCap supply, a single rail backed by 180F of supercapacitor. A reservoir of that size can meet a sudden demand for current locally, before the mains side has to respond. The maker claims noise below 0.5µV. That figure describes the supply, and a good deal of circuitry stands between it and a loudspeaker.

The third serves the company's Audio Acceleration Card, or AAC. It has six rails, 210,000µF, high-frequency filtering, a capacitor bank spread across a wide range of ESR values, and paper-foil capacitors. The allocation is the instructive part. The Renesas USB port has a rail, and so does the ASMedia USB port. The gigabit LAN, the NVMe SSD slot, the microcontroller and the display controller take the other four.

The logic is quarantine. When several circuits draw from a common rail, a change in one circuit's appetite disturbs the voltage the others see. Separate regulation narrows that path. The display controller can redraw its screen without tugging on the rail that feeds the converter's USB port.

Behind all this are four custom shielded toroidal transformers, rated at 50, 75, 75 and 250VA, for a total of 450VA, with soft-start to tame the inrush. The mains requirement is 207 to 253V AC, which matters to anyone living with a 120V supply.

*Margin: seven rails, one and six make fourteen. The number describes how the work has been divided. What the division achieves has to be judged at the converter's output.*

## A House with Rules

The chassis is CNC-machined, anodised aluminium, and it reads as a zoning plan.

On the ground floor are the transformers, AC distribution and grounding, the parts that deal directly with the mains and throw off magnetic fields as they do so. The middle floor holds the motherboard and power supplies: the computer, in other words, and what feeds it. The top floor is shielded and belongs to the AAC card, where the audio signals leave.

Distance and metal are old remedies, and they reduce interference without abolishing it. Their virtue here is order. Every noisy part has an address, and none of them shares it with the outputs.

Cooling is entirely passive. With no fans, there is no motor drawing pulses from the supply and no blade noise in the listening room. The price is that heat must leave by conduction and convection, so the machine needs air around it. A closed cabinet, or a shelf with another component resting just above the lid, would undo a sensible decision.

The top floor offers a choice of USB output, Renesas or ASMedia, selected by the user. A converter's USB input can behave differently with each host controller, so the choice is worth a patient hour with the DAC one actually owns: same file, matched level, several changes back and forth. Whichever port wins with one converter may lose with the next.

<!-- cut -->

The same floor takes a reclocked Ethernet stream input and an SSD slot with its own linear supply, synchronised to the master clock. Storage is usually treated as the computer's business. Here it has been moved upstairs and placed under the same discipline as the outputs.

What should a listener expect of all this? The design aims at steadier timing and lower interference, and if those survive the converter, the places to look are unglamorous. Take a held piano chord and follow it down: the pitch should stay firm and the upper partials should thin out evenly, with no grain creeping in as the level drops. Take a singer with a full band behind, and notice whether the voice keeps its place between the loudspeakers when the arrangement thickens. Take a chamber recording made in a real hall, and ask whether the players at the back still sit behind those at the front once everyone is playing. A prospective owner can try all three in a dealer's room in twenty minutes, preferably against a cheaper server.

*Margin: a converter with thorough input isolation and its own reclocking leaves the source less to influence. The better the DAC is at defending itself, the harder this server must work to be heard.*

![Inside a Core Audio music computer, as an owner showed it on a forum: circuit boards, copper heatpipes and yellow cabling, with one of the maker's own boards ringed in red](../../assets/photos/fade-core-audio-daido-reference-2.webp)

*Inside a Core Audio music computer, as an owner showed it on a forum: circuit boards, copper heatpipes and yellow cabling, with one of the maker's own boards ringed in red. Photo: audiophilestyle.com.*

## The Machine That Forgets Its Disks

At boot, the Atlantis Surface Memory Player loads the operating system, the player software and the music library into 64GB of RAM. This takes about a minute. From then on, whatever is held in memory can play without going back to the drives.

The arithmetic sets a limit. The storage options run to many terabytes, and 64GB is a small fraction of that, so a large collection cannot all be resident at once. Anyone with a wall of high-resolution files should ask the dealer to demonstrate how the player handles a library of that size.

The stated purpose is to bypass storage latency and to isolate playback from jitter and latency induced by the hardware. The first aim is plain enough: data already in memory does not wait for a disk. The second deserves more care. RAM is still hardware, the processor still works, and the data must still cross a controller to reach the outside world. Jitter becomes audible, if it does, at the converter's own clock. What the memory player offers is a quieter neighbourhood, with fewer drives waking and answering while the music runs.

The BIOS has been altered to suit. Control is by a 7-inch touchscreen or the Atlantis Surface remote app. Audirvana, ROON, JRiver, JPLAY and native streaming apps are on the preinstalled list, and an HDMI output serves video.

Memory playback is optional. Core Audio advises its own player for the best sound and interface, but an owner may run the machine under ordinary operating system management instead. That accommodates habit. It also permits a comparison few manufacturers make so easy: the same box, the same file, with the central idea switched on and then off.

Timing falls to four oven-controlled crystal oscillators running in PLL synchronisation. A crystal's frequency drifts with temperature, so an oven holds it at a constant one, and a phase-locked loop ties the oscillators to a common reference. The 10MHz, 75-ohm BNC connections run in both directions. The server can accept an external clock or lend its own to other Core Audio equipment. Four ovens are a method, and the result is a phase-noise plot, which Core Audio does not publish and a buyer at this price is entitled to request.

The company likens the full expression of music to an onion, to be peeled layer by layer, and says a digital source exists to reproduce music as realistically as possible. It also argues that modern dynamic range and frequency extension exceed the Redbook CD standard, so the whole chain, source first, must meet new requirements. The premise is sound: recordings are sold with more bits and higher sampling rates than CD allows. Moving those larger files is easy work for any modern computer, however. The case for the DAIDO rests on how quietly it moves them.

## Among Relatives

A Spanish show report listed the DAIDO Reference at €34,000 and the DAIDO Premium at €14,000. The €20,000 between them pays for the triple supply, the four-oven clock, the AAC card and additional storage.

The same report gave €8,000 for the DENPO Premium DAC and €7,500 each for the KAGEN Premium clock and KARUNA Premium USB interface. Put the Reference at their head and the chain comes to €57,000 before an amplifier has been mentioned.

The chain matters, because this server is mostly met in the company of its family. Show coverage from High End Munich had it with the DENPO, KAGEN and KARUNA Premium units, driving NAT Audio's Magnetostat SE preamplifier and Transmitter EVO power amplifier into Odeon Audio's Carnegie and Helix horns, with Bonsai Reference cables and a PS Audio P15 regenerator. The room was called one of the best at the show. The credit belongs to everything in it, and cannot be divided by the number of boxes to find the server's share.

Hungarian listeners have worked along similar lines. One system ran JRiver and JPlay with RAM playback, through an Entreq Challenger Infinity USB cable to a KARUNA Reference converter, then TaraLabs coax into a DENPO Reference DAC. Another went by USB into a DENPO Ultimate and on to a Core Audio DECHA power amplifier. An owner of a related i9 build reported strong results with a BiClock master clock, KARUNA Ultimate bridge and DENPO Ultimate DAC. The DAIDO Reference name has evidently been attached to Ryzen and i9 audio PCs too, so anyone reading owners' reports should check which machine is being praised.

The maker's own guidance keeps to the family: the DENPO as the ideal partner, the KARUNA Premium to refine the USB output, the KAGEN Reference as an external timing upgrade. A server with four ovens is thus offered a fifth opinion. It is also fair to wonder why so carefully fed a USB port should want refining. A buyer devoted to another maker's DAC should hear that exact pairing before signing anything.

Three matters belong on the order form, because Core Audio's own pages disagree about them.

- **Size.** The English page gives 480 × 368 × 212mm, the Hungarian page 435 × 319 × 212mm. Both say 34kg. The travel box is said to add 8kg, though the quoted transport weight is 44kg. Measure the shelf against the larger figures, and have a second pair of hands ready.

- **Storage.** One English page offers up to 2 × 8TB SATA plus 3 × 4TB NVMe. The Hungarian page has 3 × 8TB SATA plus 3 × 4TB. A later English page says up to 4 × 8TB, 32TB in all. Write down the capacity you need.

- **Software.** The Hungarian page says preinstalled software can be ordered for an extra fee, which covers licence rights but not periodic subscriptions such as ROON or Tidal. One English page lists the Android remote as available, with iOS to follow. Confirm both before paying.

There remains the sceptic's question. It was put on a forum to a Core Audio DAIDO audio PC cited at around $9,000, with an Innuos ZEN at about $3,500, including a 1TB SSD, and the ZENith Mk3 as the alternatives. Would the dearer server do more for the sound than the same money spent elsewhere in the system? The doubter, listening through Vienna Acoustics loudspeakers, was not sure the difference would be audible. At roughly $37,000, more than ten times the price quoted for that ZEN, the question has grown with the bill. In a system whose loudspeakers, room or amplifier still have an obvious fault, the answer is easy, and it isn't a server.

For the listener who has dealt with all of those, the DAIDO Reference poses a stranger problem. Every rail, floor and oven in it is an admission that the computer was the wrong thing to put near music, and at its centre there is still a computer, scheduling and switching as motherboards do. Core Audio could not evict it, since the tenant does all the work. So it was given a floor of its own and a strict set of house rules, and the outputs moved upstairs. Whether they can still hear it through the ceiling is what €34,000 asks you to go and find out.
