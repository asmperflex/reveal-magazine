---
title: "Forty Threads to Leave the Bits Alone"
seoTitle: "Taiko Audio Extreme review: owners' reports and price"
brand: "taiko-audio"
kind: "review"
layout: "noir"
ending: "brief"
next: "cards"
tier: "high"
category: "digital"
product: "Taiko Audio Extreme"
dek: "A very large computer that promises to do nothing at all to the music."
summary: "The Taiko Audio Extreme upsamples nothing. It promises to hand the converter exactly the data it was given, which ought to be one of the lighter jobs in computing."
date: "2026-06-11"
updated: "2026-12-23"
readMinutes: 9
price: "€28,000–33,600"
type: "Network Streamer"
pros: ["Gains in timing and transparency reported", "Built against vibration and noise"]
cons: ["Closed to other software", "Large, heavy and warm for a server"]
pull: "The choice is at least coherent: if you believe electrical activity inside the box is the enemy, you attend to the activity that never stops."
sources: [{"label": "taikoaudio.com: TAIKO AUDIO EXTREME VINYLAUDIO REVIEW REFERENCE PRODUCT.x80569", "url": "https://taikoaudio.com/taiko-2020/wp-content/uploads/2025/06/TAIKO-AUDIO-EXTREME-VINYLAUDIO-REVIEW-REFERENCE-PRODUCT.x80569.pdf"}, {"label": "taikoaudio.com: Taiko Audio Extreme Manual v18.x80569", "url": "https://taikoaudio.com/taiko-2020/wp-content/uploads/2025/05/Taiko-Audio-Extreme-Manual_v18.x80569.pdf"}, {"label": "taikoaudio.com: extreme high end music server", "url": "https://taikoaudio.com/taiko-2020/product/extreme-high-end-music-server/?utm_source=hifihub&utm_medium=referral&utm_campaign=product_detail"}, {"label": "The Absolute Sound: golden ear taiko audio extreme music server", "url": "https://www.theabsolutesound.com/articles/2022-golden-ear-taiko-audio-extreme-music-server/"}, {"label": "monoandstereo.com", "url": "https://www.monoandstereo.com/?cat=33"}, {"label": "Hi-Fi+: taiko audio sgm extreme music server", "url": "https://test.hifiplus.com/articles/taiko-audio-sgm-extreme-music-server/"}, {"label": "What's Best Forum: taiko audio extreme lps impressions", "url": "https://www.whatsbestforum.com/threads/taiko-audio-extreme-lps-impressions.43166/page-7"}, {"label": "Aktives Hören (Germany)", "url": "https://www.aktives-hoeren.de/viewtopic.php?p=197848&sid=74b5d471762da69fbef26d650027aed6#p197848"}, {"label": "Naim Audio Community: source first nd555 vs the world and my search for the ultimate digital front end", "url": "https://community.naimaudio.com/t/source-first-nd555-vs-the-world-and-my-search-for-the-ultimate-digital-front-end/43921/149"}, {"label": "Audiogon: taiko audio sgm extreme music server music servers docks", "url": "https://www.audiogon.com/listings/lisb9def-taiko-audio-sgm-extreme-music-server-music-servers-docks"}, {"label": "taiyoinc.jp: Extreme Router Manual", "url": "http://taiyoinc.jp/download/manual/taikoaudio/img/Extreme_Router_Manual.pdf"}, {"label": "3dnews.ru: audiofilam predlogili pk taiko audio extreme za 28 tisyach", "url": "https://3dnews.ru/1115228/audiofilam-predlogili-pk-taiko-audio-extreme-za-28-tisyach/print"}]
image: {"src": "../../assets/photos/fade-taiko-audio-extreme-1.webp", "alt": "Lid off: finned heatsinks, a black capacitor bank, copper-coloured bus bars, a wooden-trimmed transformer and two cooling blocks fed by metal heat pipes", "fit": "cover", "tone": "graphite", "credit": "Taiko Audio"}
thumb: {"src": "../../assets/photos/fade-taiko-audio-extreme-1.webp", "alt": "Lid off: finned heatsinks, a black capacitor bank, copper-coloured bus bars, a wooden-trimmed transformer and two cooling blocks fed by metal heat pipes", "fit": "cover", "tone": "graphite"}
pen: "The Bench"
---

The Taiko Audio Extreme upsamples nothing. It promises to hand the converter exactly the data it was given, which ought to be one of the lighter jobs in computing. Now read the parts list: two Intel Xeon Scalable processors of ten cores and twenty threads apiece, an Asus WS C621E Sage motherboard, 48GB of memory, an Optane drive reserved for the operating system, a 400VA linear power supply with 700,000µF of capacitance behind it, and passive cooling sized for 240W. The whole weighs 45kg. Doing what, exactly?

Taiko's answer concerns time and interference more than arithmetic. A luxury playback interface such as Roon, run on a general-purpose computer, is said to exact a sonic penalty. The company's remedy is to minimise system latency and queue depth, to keep the processes that serve the library and the operating system apart from the one that serves the music, to reduce electromagnetic interference and pollution of the power line, and to control mechanical vibration. The bits are to arrive unaltered. The argument is that the conditions under which they arrive still matter. That is a hypothesis, and it should be treated as one.

## The Idle Machine

The Dutch company, founded by Emile Bok in 2008, launched the Extreme around 2018, and the obvious suspicion about any server with this much processing power is that the power is there to be admired. Twenty physical cores will spend most of an evening's listening with very little to occupy them. On Taiko's reasoning, idleness is the point. A processor with ample headroom need not queue tasks, juggle them or lurch between states of load. A second processor allows the housekeeping to be fenced off from the playback engine by custom process allocation, so that Roon can index, fetch artwork and attend to its interface on one side while the audio data is handled on the other.

The memory follows the same logic. There are twelve modules of 4GB each, industrial parts selected by hand and matched to within 1%, chosen for low current draw and reduced refresh noise, DRAM being a component that must be rewritten continually merely to remember what it holds. A sceptic may doubt that refresh activity in a server survives the journey through a converter to a loudspeaker. The choice is at least coherent: if you believe electrical activity inside the box is the enemy, you attend to the activity that never stops.

Storage is treated likewise. The operating system sits on 280GB of PCIe Intel Optane, while the music lives on M.2 modules wired directly to the processor through Intel's VMD arrangement, bypassing the DMI link to the chipset and the traffic that shares it. Capacity is 2TB as standard, expandable to 24TB, with some sources mentioning as much as 64TB. The operating system is Windows 10 Enterprise LTSC 2019, the long-servicing edition, stripped further by Taiko. On it runs Roon.

Windows will strike some readers as an odd foundation for a machine preoccupied with quiet, since it is hardly known for minding its own business. The LTSC branch at least does without the churn of feature updates, and the stripping is evidently meant to silence much of what remains. Still, the design amounts to taking a very capable computer and then forbidding it most of what computers do.

<!-- cut -->

## Six Thousand Holes

Metal is easier to weigh than theory. A pair of server processors produces heat, and the customary solution is a row of fans, which would bring acoustic noise into the listening room and switching motors into the enclosure. The Extreme relies instead on solid copper heatsinks and still air. The surfaces that meet the processors are machined to a tolerance of 5 microns, a figure that speaks to thermal contact: a flatter interface needs a thinner film of compound to fill its gaps, and so passes heat more readily.

The chassis is a CNC-machined hybrid of copper, aluminium and Panzerholz, the last a densely compressed wood laminate, which also supplies the feet and serves as internal damping. Three materials with differing stiffness and self-damping are less likely to share one pronounced resonance than a box made of a single metal. That is a reasonable aim, though how much a solid-state computer cares about vibration remains open to argument.

Overhead, the top plate is drilled with some 6,000 holes that act as waveguides, impeding high-frequency emissions while leaving the chassis open to the air. Taiko claims 81dB of attenuation. The principle is respectable, a small aperture of sufficient depth being a poor exit for wavelengths far larger than itself.

The power supply is Taiko's own, with chokes from Lundahl and a reservoir of Mundorf and Duelund capacitors. A linear design avoids the high-frequency switching of the units found in ordinary computers, while the chokes and that very large bank of capacitance smooth what remains of the mains ripple and meet sudden demands for current from local storage. For a load as jumpy as a processor this is the expensive way of doing things, paid for in mass, heat and floor space.

The finished object measures 483mm wide, 180mm high and 455mm deep, feet included. One official listing gives the depth as 455cm, which would make it the first music server to require planning permission; millimetres are plainly intended. Of the weight there is no doubt. One owner observes that once the thing is on the rack, there it stays. The manufacturer would like that rack to offer a vibration-controlled shelf close to the floor, advice that anyone who has contemplated lifting 45kg to chest height will accept without debate.

So the metalwork has its reasons. None of them, by itself, proves that one bit-perfect source sounds unlike another.

![A later version of the Extreme, its silver aluminium chassis flanked by black heatsink fins, with USB ports and label on the rear panel](../../assets/photos/fade-taiko-audio-extreme-2.webp)

*A later version of the Extreme, its silver aluminium chassis flanked by black heatsink fins, with USB ports and label on the rear panel. Photo: Taiko Audio.*

## Where the Doubt Gives Way

For that we must turn to witnesses. I attended none of their sessions, and their statements carry the usual hazards of memory, expectation and money already spent.

The most useful is an owner who knew the Naim ND555 with two power supplies, a serious incumbent prized for pace, rhythm and timing. The Extreme was judged decisively superior for streaming. It matched or surpassed the Naim on the very quality for which the Naim is admired, and did so with more transparency and less colour: the beat kept its grip, in other words, without the player adding a flavour of its own.

Taken alone, this might be an enthusiast preferring a new purchase. What lends it weight is the complaint that came with it. The bass seemed slightly lighter than the Naim's, and went on seeming so until power cabling and network topology had been sorted out. A witness who volunteers evidence against the favourite deserves a longer hearing. The admission also means that the verdict belongs to a system, and that the box as first installed had not yet earned it.

The connection to the converter is the next exhibit. The Extreme's preferred output is Taiko's own Extreme Enhanced USB card, now fitted as standard. One owner reported that only with Taiko's specialised card did notes start with the proper snap and rhythms fall into step. The card requires drivers specific to the DAC in use, which one reviewer counted a source of minor consternation even while crediting the sound, so a buyer should confirm the pairing before money changes hands. Those whose converters want another language can specify S/PDIF or AES/EBU outputs, the latter in single, dual or quad form. Five USB ports, two copper Ethernet sockets and an SFP socket for fibre complete the useful connections.

One owner feeds a Playback Designs MPD-8 from the USB output by way of an MPS-X converter, which translates USB into P-Link, and speaks warmly of the chemistry between server and DAC. A French review, conducted at PHP Audio with the related MPD-8Ai, went further. It judged that the Extreme surpassed the Playback Designs MPS-8 SACD player, and named the Wadax Atlantis Reference as its direct rival at the top of the market.

The first of those conclusions matters more to me than the second, because it speaks to Taiko's stated ambition: that bit-perfect streaming should approach the realism of analogue master tape and the best vinyl or disc playback. Beating a good SACD player is a step that can be tested in a dealer's room. Elsewhere, a professional review using T+A's SDV 3100 HV reported excellent results. Taiko's own listening room has employed converters from Totaldac and Lampizator, amplification from Audionet and Alieno, and Alsyvox loudspeakers, which tells us what the company listens through, though nothing about what a stranger will hear at home.

What should one make of the pattern? The reported gains cluster around timing, transparency and a reduction in colour. These are the qualities one would expect to move if Taiko's account of latency and noise were correct. They are also, inconveniently, the qualities most vulnerable to suggestion.

Still, the witnesses come with different converters, and one of them had a formidable rival for comparison. The broad opinion among reviewers and owners places the Extreme at or very near the top of its category, with some speaking as though their search were over. I had expected to dismiss the premise. I can no longer do so comfortably.

![The engraved stylised T, spaced TAIKO lettering and a rectangular button lit in blue](../../assets/photos/fade-taiko-audio-extreme-3.webp)

*The engraved stylised T, spaced TAIKO lettering and a rectangular button lit in blue. Photo: Taiko Audio.*

## Not for the Restless

Prices have been quoted from roughly €28,000 to €33,600, depending on storage and region, and a 2022 American review listed $34,000. The spending does not necessarily stop there. Additional storage costs extra. The Extreme Network Card comes with every unit, but the Extreme Switch and Extreme Router, which build an isolated network for audio, are options. So are the Taiko linear power supply and DC Power Distributor that can feed them. The whole is tied together with Direct Attach Copper cables, which are network leads, whatever their initials suggest to an audiophile.

Even then the matter is unsettled. Owners disagree over whether the filtered or the unfiltered outputs of the power hardware sound better, and the answer appears to change with the system. Dedicated mains circuits are reported to make a significant difference. One owner insists that USB cables matter immensely and has been rotating several, while also experimenting with where the switch should sit and which network cables should join it.

A machine engineered so elaborately to reject interference might be expected to care less about its surroundings. The testimony says it cares a good deal.

Software presents its own bargain. Roon is what makes the Extreme pleasant to live with, yet Taiko's own TAS/XDMS software, described as in development, is reported to sound better while offering a leaner user interface. The owner may therefore have to choose between browsing a library in comfort and hearing it at its reported best. Installing anything else is no way out, since the manufacturer warns that additional software degrades the sound and may incur service charges.

There are consolations. Setup and maintenance can be handled remotely, and hardware and software are designed to be upgraded in modules, which offers some protection against obsolescence in a category built on computer parts. Patience may be required too: long waiting lists and supply delays were reported during the pandemic, so ask for a delivery date before paying a deposit.

My verdict, then, is conditional. The engineering is substantial and internally consistent, and the witnesses are more persuasive than I anticipated. But the central mechanism, by which a quieter and less hurried computer changes what emerges from a competent DAC, is still better asserted than demonstrated, and a controlled, level-matched comparison would do more for my conviction than another dozen endorsements. A buyer can come close to supplying one. Audition the Extreme with your own converter, your own cables and, if the dealer will permit it, your own network, against the source you already own.

Those who like to tinker with their computers should look elsewhere, as should anyone who wants convenience above all. For everyone else, the risk is subtler. Forty threads have been marshalled so that the bits may be left alone; the switch, the router, the mains and the cables will enjoy no such peace.
