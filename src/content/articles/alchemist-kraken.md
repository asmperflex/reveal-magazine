---
title: "Six Picofarads Behind the Urchin Heatsinks"
seoTitle: "Alchemist Kraken review: owners' reports and price"
brand: "alchemist"
kind: "review"
layout: "noir"
ending: "night"
next: "index"
tier: "high"
category: "amplification"
product: "Alchemist Kraken"
dek: "A small integrated with a sculpted face, a warm voice and a limit that comes early."
summary: "Step into the side alley and the palace becomes a brick box. Every old commercial street has one: a frontage of pilasters, carved brackets and deep, shadowed cornice that persuades the passer-by of tall rooms and a grand stair, until the view in profile shows a plain building with a pitched roof."
date: "2026-10-31"
updated: "2026-12-23"
readMinutes: 9
price: "about £399 / 1990s UK, from memory"
type: "Integrated Amplifier"
pros: ["Warm, tube-like sound in reviews", "Unusual looks with real heatsinking"]
cons: ["Modest output before distortion", "No service manual to be had"]
pull: "And still, reviews spoke of a warm, tube-like sound."
sources: [{"label": "AudioKarma: Kraken bias setting", "url": "https://audiokarma.org/forums/threads/desperately-looking-for-bias-setting-help-alchemist-kraken-adp8.1091355/"}, {"label": "diyAudio: repairing a Kraken", "url": "https://www.diyaudio.com/community/threads/transistor-question-trying-to-repair-alchemist-kraken.301444/"}, {"label": "Naim Audio Community: best-looking vintage hi-fi", "url": "https://community.naimaudio.com/t/best-looking-vintage-hifi-gear/24796/745"}, {"label": "Audiogon: integrated amplifiers for the Magnepan 1.6QR", "url": "https://forum.audiogon.com/discussions/integrated-amp-for-magnepan-1-6qr"}, {"label": "StereoNET: Kraken APD6 owner's listing", "url": "https://www.stereonet.com/forums/topic/533045-fs-alchemist-kraken-apd6-class-a-integrated-amplifier-2-x-55w/"}, {"label": "Hifi Pig: Audio Resurgence Kraken AR6A review", "url": "https://www.hifipig.com/?p=244096"}, {"label": "Audiograde: the history of Alchemist", "url": "https://audiograde.uk/spotlight-on-alchemist-products/"}, {"label": "Saba-Forum (Germany): Alchemist Kraken", "url": "http://saba-forum.dl2jas.com/index.php/Thread/9595-Alchemist-Kraken-Verst%C3%A4rker/"}]
image: {"src": "../../assets/photos/cut-alchemist-kraken-front.webp", "alt": "The Kraken APD6A Mk II: brushed silver front, three gold knobs, a blue lamp and black heatsinks spreading from both sides.", "fit": "contain", "tone": "studio", "credit": "alchemisthifi.info"}
thumb: {"src": "../../assets/photos/cut-alchemist-kraken-front.webp", "alt": "The Kraken APD6A Mk II: brushed silver front, three gold knobs, a blue lamp and black heatsinks spreading from both sides.", "fit": "contain", "tone": "studio"}
pen: "The Column"
---

Step into the side alley and the palace becomes a brick box. Every old commercial street has one: a frontage of pilasters, carved brackets and deep, shadowed cornice that persuades the passer-by of tall rooms and a grand stair, until the view in profile shows a plain building with a pitched roof. It is perfectly serviceable, and considerably lower than its own face.

The Alchemist Kraken has such a face. In original form it wore a grey-green crackle finish, with heatsinks that bristled from its flanks like sea urchins, promising something fierce, rare and thermally extravagant within. Behind them sits a fairly ordinary circuit.

## The frontage

It would be premature to hold that against it. A frontage is an argument, and this one was made with conviction. The Kraken came from Alchemist, founded in London in 1989 by people who had left Musical Fidelity, and it was the product that put the firm on the map. Andy Light and Glen Gayle are the names attached to it. A reviewer looking back recalls a price of £399 with its separate power supply. To enthusiasts abroad it was something of an exotic. It was sold as a Class-A design, and its appearance did much of the persuading. A rough, mineral-coloured coating suggests laboratory equipment. Spines suggest a great quantity of heat in need of escape, and heat, to a listener raised on the lore of Class-A, suggests current flowing generously whether the music asks for it or not. At least one example was dressed in stainless steel, and later units wear other clothes again.

The heat is real enough. Reviews remarked that the side heatsinks reached temperatures that hurt, and one Audiogon contributor wrote that the amplifier "runs hot" and called it "pure class-a." The fins themselves have been described as potentially painful to touch. One forum member prefers the original crackle coating, and it is easy to see why: it belongs to the spines in a way that brushed metal does not.

A reputation for the exotic did not keep every unit in rarefied company. Another forum member recalls Richer Sounds, the British retailer, buying up remaining stock of the crackle-finished integrated and its companion CD player, which suggests that some buyers met this exotic creature at a bargain price. That changes nothing inside the case. It does remind us that mystique and market value are separate quantities.

## Behind the wall

A DIY analyst has read the inside of an original unit closely, and the reading is sober. The input is a differential stage built around BC550B small-signal transistors. The voltage amplification stage, which produces nearly all of the output voltage swing, is a single TIP32C. The drivers and output devices form complementary Sziklai pairs, a well-understood configuration in which a driver of one polarity commands an output transistor of the other. None of this is strange. Competent amplifiers have been made this way many times.

The oddities lie at the edges. Where one might expect an adjustable multiplier to set the quiescent current, there are two MPSA92 transistors wired as diodes. Current limiting is handled by more MPSA92s connected the same way, one pair for the negative branch and another for the positive. Resistor values in the driver and output stages are asymmetric. Unusual choices can be clever ones, but the measurements offer little to suggest that these were.

![The Kraken from the rear: brushed silver top cover between black finned heatsinks, gold binding posts and RCA inputs.](../../assets/photos/cut-alchemist-kraken-rear.webp)

*From the rear: gold binding posts, RCA inputs, a mains inlet and a green earth terminal, all between the fins. The plate reads "Designed and manufactured in London". Photo: alchemisthifi.info.*

The central finding concerns a much smaller current than the one the Class-A story dwells upon. The analyst found only about 500 microamps running through Q7, in the voltage amplification stage. A transistor must charge and discharge the capacitances around it in order to move its output voltage, and it can do so no faster than the available current allows. A TIP32C is a power device, with far more internal capacitance to feed than a small-signal part. Half a milliamp is a meagre ration for it. The result was a slow slew rate, and high distortion above 10 watts.

The external Miller capacitor, the small component that governs how the stage rolls off and helps keep the feedback loop stable, was a mere 6 picofarads. At the output there was originally no Thiele network, the modest inductor and resistor that isolate an amplifier from the capacitance of cable and loudspeaker. Later units received only a ferrite-cored Toko inductor, which a former chief engineer of the company thought likely to saturate.

The same engineer, who has said that he designed the Axiom/Maxim integrated but not the Kraken, did not spare it. It "slewed like a sloth," by his account, and at 50 watts and 25 kHz it could have served as a triangle-wave generator. That is what a sine wave begins to resemble when an amplifier can no longer follow its curve and travels in straight ramps instead.

<!-- cut -->

## Is pleasant error a virtue?

He also said that it sounded great. He said it measured poorly. Here the story stops being a simple exposure, because he let both statements stand.

The figures are blunt. The analyst put total harmonic distortion at roughly 5 percent at 30 watts in original form. The factory specification reportedly allowed up to 1 percent at 28 watts into 8 ohms, already a permissive limit, and the measured unit stood well outside it. The poster who cited that allowance listed in his own signature a Saba 9241 power amplifier, rated at 0.03 percent at 20 kHz and 70 watts into 4 ohms. The comparison needed no comment. Another forum member observed that the original design could not positively distinguish itself on the bench from far cheaper mass-market amplifiers.

And still, reviews spoke of a warm, tube-like sound. One Audiogon contributor called it a "nice non-solid-state sounding amp" and considered it for a kitchen system, which is affection of a relaxed and unceremonious sort. Another likened that quality to Electrocompaniet's solid-state amplifiers, which he also heard as valve-flavoured.

There is a physical account that fits. Distortion in the Kraken is reported to be dominated by the second harmonic, a tone one octave above the note that provoked it. Because the octave is so closely related to the fundamental, the ear tends to fold it into the timbre. A cello may seem thicker through the body of the note, a voice rounder at its edges, without any sign that something has been added.

The effect would be expected to grow with level, and to turn less benign as the music grows denser. The same nonlinearity produces sum and difference tones, and with many instruments sounding at once these have no tidy relation to what was played. They would tend to fill the gaps between desks of strings and leave a massed chord congested. A stage short of slewing speed, meanwhile, has its greatest difficulty with large signals at high frequencies. A cymbal struck hard is the obvious candidate: the stick's contact could blur into the wash of metal that follows it. A listener at moderate volume with a string trio and another pushing a full orchestra might reasonably describe two different amplifiers.

One forum analyst went further, suggesting that the Class-A story and the second-harmonic signature were wrapped around a technically imperfect circuit in order to sell it. That is a claim about intention, and nothing in the circuit can prove intention. A flaw can be heard with pleasure without anyone having planned the pleasure.

The Class-A claim itself deserves a little arithmetic. The unit examined was idling at about 350 milliamps as delivered, and 300 milliamps was suggested as an operating point for Class-A at elevated room levels. If that is the figure for each channel's output stage, ordinary push-pull theory puts the pure Class-A region at roughly one and a half to two watts into 8 ohms, beyond which the amplifier carries on in Class-AB. Two watts can be quite loud through a sensitive loudspeaker. It is still a small room inside a large facade.

Owners have circled the same question from the mains side. A seller of an APD6 rates his at 55 watts a side, with only the first ten in Class A. One poster notes that the rear panel is marked 110 watts maximum consumption. Another owner, seeing only 0.3 to 0.4 amps drawn from a power conditioner, less than he expected, wondered whether his unit was truly running in Class-A at all. Mains draw and output bias are different measurements, so his reading cannot settle the matter.

![Inside the Kraken: green circuit boards, large black capacitors, brass standoffs and red and black wiring.](../../assets/photos/fade-alchemist-kraken-inside.webp)

*Inside the Kraken: green circuit boards, large black capacitors, long brass shafts behind the knobs, and gold binding posts. Photo: alchemisthifi.info.*

What happens if the error is removed? The analyst replaced the Q3 and Q4 diode arrangement with a conventional multiplier and raised the Miller capacitor from 6 to 56 picofarads. Distortion came down to 0.16 percent at 30 watts and 20 kHz, and to 0.003 percent in Class-A operation. These are the numbers of a well-behaved amplifier. Whether it remains the amplifier that people liked is the awkward part, since a circuit cured of its second harmonic may also be cured of the quality that made someone want it in the kitchen.

Frequency response was never the quarrel. The analyst judged it impeccable from 20 Hz to 20 kHz, in modified and original channels alike. The important exception concerns age: the original unit had lost 12 to 15 dB between 1 kHz and 20 Hz because its feedback capacitors had dried out, and a modified unit measured flat once they were replaced. A tired Kraken may therefore sound thin, its double basses reduced to pluck and outline, for reasons that have nothing to do with its designer. Anyone judging its warmth from a neglected sample may be judging the capacitors.

## Who should walk past

The testimony on loudspeakers is fairly consistent: the Kraken likes 8 ohms and an easy load. The contributor who put it that way also reported satisfactory results with Duevel Planets, a 4-ohm design, and with the Acoustic Energy AE105SE, so the rule bends. Another suggested the compact Usher S520 as a likely partner. Acoustic Energy's AE1, on the other hand, was judged a poor match, because it wants a powerful amplifier with a tight grip.

The owner of a difficult loudspeaker should keep walking. I would include most Magnepan owners, although the evidence there is divided. A seller posting in a Magnepan 1.6QR discussion offered a matching Kraken amplifier and preamplifier set and spoke of Class-A operation with plenty of current. Others recommended Plinius and Classe integrateds of 100 to 150 watts per channel for the same panels, or Accuphase and Pathos. With so modest a distortion-limited output from the Kraken, the larger amplifiers seem the safer counsel.

Capacitive loads are another warning. Simulation showed a tendency to oscillate into them, and the suggested remedy was an output network of 2.2 ohms in parallel with 2.2 microhenries. Owners of highly capacitive cables should take that seriously.

So should anyone who wants an appliance. No service manual is available, and at least one owner has been left unsure of the correct bias setting. One repair history is sobering: a right channel that failed twice, a D1047 output device replaced with an NTE36, a burned-out woofer possibly linked to a speaker short, and then the report that the amplifier had "quit again." One account is not a failure rate, but it shows what ownership can involve.

Parts are a further complication. The Sanyo B817 and D1047 transistors reported in one unit are obsolete and hard to find as genuine complementary pairs, while generic copies may arrive ungrouped and need matching. The former chief engineer has said that TIP35 and TIP36 devices were commonly fitted, in F grade, with C grade acceptable in the Kraken. That gives a competent technician somewhere to begin.

The measurement purist will have left already. The buyer drawn to the later relaunch by Audio Resurgence, under the Alchemist name, should know that it is a new amplifier, rated at 50 watts into 8 ohms and priced from £1,250, with moving-magnet phono as a £75 option and no DAC or streaming. One Naim forum member noted those absences while also insisting that it "does sound super and can drive anything." That last judgement sits uneasily beside the advice about easy loads. It concerns the relaunched product, and should not be read backward onto an ageing original.

Who remains? Perhaps someone with a benign 8-ohm loudspeaker, a trustworthy repairer, a tolerance for hot spines and an honest liking for a sound that may owe part of its body to its own imprecision. There is nothing foolish in that liking. People have always been fond of buildings whose fronts told them stories, and some go on living happily in the low brick rooms behind. The harder question belongs to whoever opens the lid with a 56-picofarad capacitor in hand: having seen the side of the house, do you rebuild it to match the front, or leave it as the place somebody loved?
