---
title: "Aqua Formula xHD: Four Ladder Boards and a Saturated Core"
seoTitle: "Aqua Acoustic Quality Formula xHD review: owners' reports and price"
brand: "aqua-acoustic-quality"
kind: "review"
layout: "ledger"
ending: "checklist"
next: "feature"
tier: "high"
category: "digital"
product: "Aqua Acoustic Quality Formula xHD"
dek: "An Italian converter that builds its ladder by hand and ends in a transformer."
summary: "A violin maker who refuses a pressed plate takes a wedge of spruce instead and brings it down with gouge and thumb plane, flexing it, tapping it, holding it to the window, then taking off a little more. He has turned down the factory's mould and its schedule."
date: "2026-04-18"
updated: "2026-12-23"
readMinutes: 10
price: "$17,000–18,600"
priceUsd: 17000
type: "Reference DAC"
pros: ["Rich midrange", "Boards can be replaced as technology moves"]
cons: ["Transformers can saturate in deep bass", "A strong rival costs far less"]
pull: "A luthier who takes too much from a plate cannot put the wood back, and so at some point he must stop, string the thing and call it a violin."
sources: [{"label": "The Absolute Sound: aqua acoustic quality linq network interface la diva m2 cd transport and", "url": "https://www.theabsolutesound.com/articles/aqua-acoustic-quality-linq-network-interface-la-diva-m2-cd-transport-and-formula-xhd-rev-2-dac/"}, {"label": "Stereophile: recommended components 2019 edition digital processors", "url": "https://www.stereophile.com/content/recommended-components-2019-edition-digital-processors"}, {"label": "monoandstereo.com: aqua acoustic quality formula xhd dac upgrade review part one", "url": "https://www.monoandstereo.com/aqua-acoustic-quality-formula-xhd-dac-upgrade-review-part-one/"}, {"label": "Audiogon: aqua formula xhd rev 2 reference cost no object dac weinhart design s reference", "url": "https://www.audiogon.com/listings/lisbc864-aqua-formula-xhd-rev-2-reference-cost-no-object-dac-weinhart-design-s-reference-da-converters"}, {"label": "What's Best Forum: what specifically is better or different about the wadax design how do these", "url": "https://www.whatsbestforum.com/threads/what-specifically-is-better-or-different-about-the-wadax-design-how-do-these-design-choices-manifest-in-better-sound.35197/page-11#post-816036"}, {"label": "Audiogon: absolute top tier dac for standard res redbook cd", "url": "https://forum.audiogon.com/discussions/absolute-top-tier-dac-for-standard-res-redbook-cd/by_member?username=audiotroy#masthead"}, {"label": "Hifisentralen (Norway): utskte r2r dacer fra italienske aqua n i norge", "url": "https://www.hifisentralen.no/forumet/threads/uts%C3%B8kte-r2r-dacer-fra-italienske-aqua-n%C3%A5-i-norge.92366/#post-2763696"}, {"label": "aquahifi.com: formula xhd", "url": "https://www.aquahifi.com/formula_xhd.html"}, {"label": "hificlub.co.kr", "url": "https://www.hificlub.co.kr/review/?q=YToyOntzOjEyOiJrZXl3b3JkX3R5cGUiO3M6MzoiYWxsIjtzOjQ6InBhZ2UiO2k6Mzt9&bmode=view&idx=162906692&t=board&category=r8S6020N30"}]
image: {"src": "../../assets/photos/fade-aqua-acoustic-quality-formula-xhd-1.webp", "alt": "La Diva transport, reporting \"no disc,\" rests above the Formula and its row of six input buttons, with books standing by at the left.", "fit": "cover", "tone": "graphite", "credit": "tonepublications.com"}
thumb: {"src": "../../assets/photos/fade-aqua-acoustic-quality-formula-xhd-1.webp", "alt": "La Diva transport, reporting \"no disc,\" rests above the Formula and its row of six input buttons, with books standing by at the left.", "fit": "cover", "tone": "graphite"}
pen: "Owners' Dossier"
---

A violin maker who refuses a pressed plate takes a wedge of spruce instead and brings it down with gouge and thumb plane, flexing it, tapping it, holding it to the window, then taking off a little more. He has turned down the factory's mould and its schedule. In exchange he accepts weeks of labour and the knowledge that every error will be his own. Nothing is promised.

The designer who passes over the off-the-shelf converter chip and builds a resistor ladder from discrete parts has made a similar wager. Gone are the silicon vendor's internal network, its built-in digital filter, its oversampling arithmetic and its application note. In their place comes the burden of every switching decision that a few square millimetres would otherwise have made for him. Aqua Acoustic Quality took on that burden in the Formula xHD. The ladder is its own, the logic is its own, and the filtering is pared to very little. At the balanced output, all of it passes through a part of far older lineage: a transformer.

## The Ladder as Joinery

Aqua was founded in Milan in 2010, and the Formula arrived around 2016 as its flagship, later offered in xHD and Rev.2 forms. The xHD asks roughly $17,000 to $18,600, serious money that still sits well below the upper tier of converters. Its footprint is conventional, 450 by 370 by 100 mm, and it weighs a moderate 9 kg. The interesting mass is in the decisions.

The conversion system, which Aqua calls Optologic, is a 24-bit sign-magnitude R2R ladder assembled from high-precision metal-film surface-mount resistors. These are manufactured parts, of course; the luthier analogy stops well short of anyone whittling a resistor. The craft lies in what is asked of them and how they are arranged. A sign-magnitude ladder treats polarity separately from level, so a quiet signal hovering around zero need not throw the largest bit of the network back and forth with every crossing. It is a joiner's solution: put the seam where it will bear the least stress.

There are four identical converter boards, two per channel, driven by signals from a custom-programmed FPGA. Between that digital brain and the analog branches of the ladder stand opto-couplers, which provide galvanic and magnetic isolation. Instructions cross as light, while the electrical noise of clocking and logic is denied a copper bridge. The USB input repeats the idea in miniature, with a two-stage arrangement of XMOS xCore XE216 and FPGA whose decoding and clock generation float in isolation. An STM ARM microcontroller serves as main processor.

The power supply follows the same drawing. Digital and analog sections each have their own transformer. Regulation is discrete, using bipolar transistors, MOSFETs, JFETs and ultra-fast diodes. The capacitors are tantalum, OS-CON solid polymer and double-metallised MJP types, with six electrolytics as the exceptions, a number precise enough to suggest that somebody counted them with mild regret. Total consumption is 58 VA.

The most severe line on the sheet concerns the signal path, which is direct-coupled, with no capacitors in it. The single-ended output continues in that spirit through a discrete JFET and bipolar stage. The balanced output takes another route, and we shall come to it.

The published figures are orderly: 20 Hz to 22 kHz within 0.5 dB either way, linear phase, channel separation above 105 dB, and THD+N of 0.016 per cent at 1 kHz and full level. *Stereophile*'s measurements found the response flat through the audible band at all sample rates, with a slight rolloff below 25 Hz and a very slight rise toward 100 kHz at the higher rates. On frequency response, at least, the drawing and the object agree.

![Green boards, blue trimmers and red and white components beneath a dark metal cover: the design decisions laid out in plan.](../../assets/photos/fade-aqua-acoustic-quality-formula-xhd-3.webp)

*Green boards, blue trimmers and red and white components beneath a dark metal cover: the design decisions laid out in plan. Photo: positive-feedback.com.*

<!-- cut -->

## What Was Left Out

A design is also the sum of its omissions, and the largest here is the digital reconstruction filter. The Formula does no oversampling and no upsampling. It runs at 1x, and a simple analog low-pass filter does whatever filtering follows conversion.

Aqua states its reasoning in terms an engineer might find uncomfortably warm: digital filtering, the company believes, departs from the emotional content of music. The colder version of the argument is that a steep digital filter computes new samples and spreads a transient's energy across time, and that a designer may prefer to leave the recorded values as they arrived. The colder version of the objection is that sampling theory asks for reconstruction, and that a gentle analog slope leaves ultrasonic images a textbook converter would remove. Forum opinion divides just there. Some call the omission a flaw; others call it the point.

In practice, the choice of filter moves upstream, to anyone who wants to make it. A computer running HQPlayer can upsample and filter before the data ever reaches the Aqua, and one owner found that feeding it Quad DSD in this way gave the best results after the xHD upgrade. Another preferred to send PCM only and leave the numbers alone. Both positions are coherent. The first uses the Formula as the last station in a sophisticated software chain; the second takes Aqua at its word.

The DSD route carries a question of its own. The specification is generous: DSD512 over USB, DSD256 over I2S and DSD64 by DoP through the other inputs. PCM reaches 768 kHz over USB and I2S, and 192 kHz over S/PDIF and AES/EBU. What happens to a one-bit stream once it meets a 24-bit ladder is less plainly described, and at least one sceptic has argued that conversion inside the DAC undoes the very work HQPlayer was hired to do. A format list tells us what a socket will take, and nothing about the path beyond it. A buyer for whom DSD is central should ask Aqua to draw that path.

Connection is otherwise well provided for. There is Aqua's AQlink I2S on an RJ45 socket, coaxial S/PDIF on both BNC and RCA, AES/EBU, USB Type B and provision for modular inputs, among them AT&T ST fibre and TOSLINK. The I2S link is where the company's own system logic shows. It can join the Formula to the LinQ and the La Diva M2, carrying clock and data on separate lines instead of folding them together as S/PDIF does. One reviewer credited that interface in particular for how well the three worked together, and one owner called his LinQ and Formula xHD pairing the best digital setup he had found.

Among servers, a dealer favours the Formula behind a Taiko, and a long-term review paired it with the Wolf Audio Systems Alpha 3SX to outstanding effect. The choice of source deserves that attention for a reason we shall meet on the test bench.

## The Exit Wound

![From behind, the transport and its silver tray lid sit above the converter, where XLR and RCA outputs offer two very different ways out.](../../assets/photos/fade-aqua-acoustic-quality-formula-xhd-2.webp)

*From behind, the transport and its silver tray lid sit above the converter, where XLR and RCA outputs offer two very different ways out. Photo: tonepublications.com.*

The XLR output is transformer-coupled. On paper this is a respectable choice. A transformer can deliver a balanced signal and break the direct electrical connection to the next component without adding another active stage. It is also a physical object with a magnetic core, and a core can hold only so much flux. For a given signal level, the demand on it rises as frequency falls. Ask too much and it saturates, and the waveform stops resembling what went in.

That is what John Atkinson of *Stereophile* found on his bench with an early sample. The third harmonic from the balanced outputs stood at -20 dB, which is 10 per cent, and below 80 Hz the waveform clipped. He attributed the behaviour to saturation of the output transformer cores. There is no gentle way to draw that. A converter whose every upstream choice argues for leaving the data untouched was adding, at its last step, a distortion product one tenth the size of the signal.

The ear would not necessarily file such an addition under damage. The third harmonic of a 60 Hz note falls at 180 Hz, an octave and a fifth above it, where cellos and male voices keep much of their weight. Bass treated this way can seem fuller while its pitch and outline grow less distinct.

A later sample measured very differently, with distortion down at -60 dB, or 0.1 per cent. That is a hundredfold reduction and deserves full credit. It is also still about six times the manufacturer's THD+N figure.

Output impedance wandered too. Aqua specifies 10 ohms at the RCA sockets and 600 ohms at the XLRs. *Stereophile* measured 100 ohms single-ended on the original sample, and balanced values from 24 to 68 ohms; the later sample ran from 61 to 238 ohms balanced. Output level moved more modestly. Against a claimed 2.4 V RMS single-ended and 3.8 V balanced, the first unit produced 2.8 V and 3.84 V, the second 2.61 V and 3.52 V. Two samples that differ this much in impedance and distortion are, to the preamplifier that follows, two different sources.

Atkinson also measured poor rejection of word-clock jitter. No change of output socket will answer that one. It belongs to the other end of the box, and it is the best argument for taking care over what feeds the Formula.

The alternative to the transformer is on the same rear panel. The RCA pair leaves through the JFET and bipolar stage, continuous with the direct-coupled philosophy inside, into a minimum load of 10 kohms. A prospective owner with a single-ended preamplifier input has good reason to try it first. One who needs balanced operation should ask which revision of the output is in the box, and listen with organ pedals or double bass at realistic level, since low frequencies are where a core confesses.

Candid partners raise the stakes. Merrill Audio's Christine preamplifier and Element 118 monoblocks have been praised for letting the converter's qualities show, and electronics of that kind will show all of them. YG Acoustics Carmel 2 loudspeakers were said to benefit from the Formula's rich midrange and lower bass. It is fair to wonder how much of such richness belongs to the ladder, how much to the omitted filter and how much to harmonics acquired on the way out. Moving the cables from XLR to RCA, with levels matched, would be an instructive first experiment.

## Built to Be Revised

The chassis is modular, with separate boards for key circuits, so that the converter can be upgraded instead of replaced. As a stance against planned obsolescence it is admirable. It also means that the name on the front panel does not fix what is behind it, and that an opinion about "the Formula" needs a date and a revision before it can be used.

Time is a further variable. Some owners report that hundreds of hours pass before the sound settles, particularly after an upgrade. A buyer may treat that as the normal life of new circuitry or as a long while to wait for a verdict. Either way, the first question at a demonstration should be how much use the unit has had.

The verdicts themselves do not converge. Herb Reichert heard the Formula xHD as "thicker and more ponderous" than his reference, the HoloAudio Spring "Kitsuné Tuned Edition" Level 3, and judged it "too opaque for a perfectionist DAC at any price." That was in his system, and it is a severe sentence: density bought at the expense of the view through it. It sits awkwardly beside the praise for midrange richness heard with the Carmel 2, though the two reports may describe one trait. Weight that fills out a lean loudspeaker can clog a system already well supplied with it.

A dealer who finds the Formula very musical nonetheless concedes that it does not dig out the last of the air and resolution he hears from the Davinci. One listener scored the MSB Select DAC II far ahead, 100 per cent to the Aqua's 77. Another dealer's account has the early adopter Mike Lavigne replacing his Formula with a $90,000 MSB Select, which says something about the price of the next step he wanted. One forum member holds that the Denafrips Terminator sounds much better; a dealer replies that the comparison was made against the older, pre-xHD Formula. The T+A DAC 8 DSD has its advocate as a strong value choice, especially when fed DSD512. Several of these disputes could not be settled without knowing which boards were in which case.

The decisions are easier to judge. The sign-magnitude ladder, the four boards, the optical barrier and the divided supply form a consistent argument, and the refusal of the digital filter follows from it, whatever one thinks of the premise. The balanced transformer is where the argument met a material limit, severely in one sample and far more mildly in a later one. For a single-ended system, the case for hearing a Formula is a good deal simpler than for a balanced one.

The modular case offers the means to revise such things, and with it the risk that revision changes what an owner had come to like. One met exactly that after an analog board upgrade. The character, he said, had gone from "Italian romance" to something more "German teutonic," less organic in its presentation until further burn-in brought it round.

A luthier who takes too much from a plate cannot put the wood back, and so at some point he must stop, string the thing and call it a violin. Aqua has spared itself that moment. Its owners inherit the question instead: after enough boards have been exchanged, which one was the instrument they fell for?
