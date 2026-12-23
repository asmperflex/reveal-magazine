---
title: "Threshold SA/12e Keeps the Voltage Stage Out of the Argument"
seoTitle: "Threshold SA/12e review: owners' reports and price"
brand: "threshold"
kind: "review"
layout: "noir"
ending: "night"
next: "cards"
tier: "high"
category: "amplification"
product: "Threshold SA/12e"
dek: "A Stasis monoblock with a very high bias, watched by a servo that never looks away."
summary: "Every loudspeaker talks back. Its impedance rises and falls with frequency, its phase angle shifts, and its moving parts store energy and return it to the amplifier that sent it."
date: "2026-07-17"
updated: "2026-12-23"
readMinutes: 9
price: "$14,400 / pair, US, Stereophile, December 1990"
priceUsd: 14400
type: "Power Amplifier"
pros: ["High bias held steady by a servo", "Drives difficult loads"]
cons: ["Runs hot", "Bias figure and age need checking"]
pull: "Output devices carry substantial current at all times, and as they warm, their conduction characteristics change."
sources: [{"label": "Stereophile: Threshold SA/12e measurements (1990)", "url": "https://www.stereophile.com/content/threshold-stasis-sa12e-power-amplifier-measurements"}, {"label": "Stereophile: Threshold SA/12e review, page 2", "url": "https://www.stereophile.com/content/threshold-stasis-sa12e-power-amplifier-page-2"}, {"label": "SoundStage! Ultra: reliving the Krell FPB 600 and Threshold SA/12e", "url": "https://www.soundstageultra.com/index.php/features-menu/25-opinion/121-power-of-the-past-reliving-the-krell-fpb-600-and-threshold-sa12e-amplifiers"}, {"label": "Audio Heritage (Japan): Threshold SA/12e", "url": "https://audio-heritage.jp/THRESHOLD/amp/sa-12e.html"}, {"label": "Audiogon: seeking a Threshold power amplifier", "url": "https://forum.audiogon.com/discussions/seek-a-threashold-power-amplifier"}, {"label": "diyAudio: SA/12e tune-up questions", "url": "https://www.diyaudio.com/community/threads/threshold-sa-12e-tune-up-questions.331584/"}, {"label": "AudioKarma: the Threshold owners' thread", "url": "https://audiokarma.org/forums/threads/the-threshold-owners-thread.746249/page-2"}, {"label": "Audio Science Review: vintage amplifiers", "url": "https://www.audiosciencereview.com/forum/index.php?threads/carver-m-1-5t-review-vintage-amp.30983/page-4"}, {"label": "DaStereo (Russia): Threshold SA/12e monoblocks", "url": "https://dastereo.ru/t/threshold-sa-12e-topovye-monobloki-250vt-kl-a/168466/8"}]
image: {"src": "../../assets/photos/fade-threshold-sa-12e-room.webp", "alt": "The black Threshold SA/12e on a wooden floor, with a ventilated top, finned side heatsinks and front handles", "fit": "cover", "tone": "graphite", "credit": "diyaudio.com"}
thumb: {"src": "../../assets/photos/fade-threshold-sa-12e-room.webp", "alt": "The black Threshold SA/12e on a wooden floor, with a ventilated top, finned side heatsinks and front handles", "fit": "cover", "tone": "graphite"}
pen: "Letter from the Forums"
---

Every loudspeaker talks back. Its impedance rises and falls with frequency, its phase angle shifts, and its moving parts store energy and return it to the amplifier that sent it. A conventional output stage has to absorb all this while doing two jobs at once: setting the voltage that describes the signal, and supplying whatever current the loudspeaker demands at that voltage. As the demand changes, the devices' current swings, their temperature moves, their operating point wanders, and the gain they provide comes to depend in some small measure on what hangs from the output terminals. Negative feedback can correct much of this after the fact. A designer can also arrange matters so that less of it happens, which was the thinking behind Stasis, the circuit Threshold developed under Nelson Pass and used in the SA/12e.

Give voltage to one stage. Give current to another, in parallel. Run both in Class A, and connect both directly to the speaker.

## Two Jobs, Two Stages

In the SA/12e, a pure Class A voltage amplification stage sets the output, while a separate Class A stage, built from multiple transistors, supplies the bulk of the current. Because the voltage stage is isolated from the current fluctuations, the loudspeaker's shifting appetite has far less opportunity to disturb its gain.

The front end follows the same habit of keeping each device in comfortable conditions. J-FETs form the input, chosen for low noise and high input impedance, and they work in cascode, an arrangement that holds the voltage across the input device nearly constant so that the signal cannot easily modulate its behaviour. They feed cascoded bipolar current mirrors, then complementary voltage followers. Double-regulated constant-current sources set the operating conditions, which puts two barriers between supply ripple and the circuitry most sensitive to it.

Around this sit high-precision metal film and wound resistors, glass-epoxy boards, custom RCA connectors with Teflon insulation and gold plating, specially designed XLR inputs and large gold-plated speaker terminals.

How well does the division of labour work? Output impedance offers one test. Threshold specified 0.05 ohms or less; Stereophile measured below 0.032 ohms from 20Hz to 1kHz, and below 0.04 ohms at 20kHz, for loads of 2 to 8 ohms. At 0.032 ohms against a nominal 8, the damping factor works out to 250. The consistency matters more than the headline number. Even a loudspeaker whose impedance swings widely will see very little change in frequency balance from a source resistance this low.

Rated output is 275W continuous into 8 ohms, 20Hz to 20kHz, although a second published claim gives 250W into 8 and 500W into 4. Stereophile found clipping, at 1% THD, at 310.9W into 8 ohms, 542W into 4 and 898.9W into 2.

Halving the load does not quite double the power. It rarely does outside a brochure. The 2-ohm figure still approaches three times the 8-ohm one, and at 850W into 2 ohms distortion plus noise stayed well below 1%. Official current capability is 70A continuous and 200A peak; since the 2-ohm clipping figure implies about 21A RMS, that test comes nowhere near the claimed limit.

Distortion at rated output is specified at 0.1%, and Stereophile saw THD plus noise barely exceed that figure above 18kHz at 250W into 8 ohms. Frequency response runs officially from DC to 100kHz, and measured flat within 0.1dB from 20Hz to 20kHz at 1W into 8 ohms. Noise is specified below -100dB. Slew rate is 50V/µs, against the 8V/µs or so that a 20kHz sine needs at rated output.

System builders should look hardest at the inputs. Gain is officially +26.6dB; Stereophile measured 27.5dB unbalanced and 26.7dB balanced, the latter putting full output into 8 ohms at 2.3V. Unbalanced input impedance is an easy 50k ohms. Balanced input impedance is 600 ohms, which is a different proposition altogether. Check that the preamplifier can drive it before blaming anything else for thin bass.

<!-- cut -->

## Holding the Bias Still

Class A has a plain enemy, and the amplifier makes it itself. Output devices carry substantial current at all times, and as they warm, their conduction characteristics change. Left alone, the current can climb, which makes more heat, which raises the current again. Set the bias timidly and the amplifier leaves Class A sooner than intended. Set it boldly without control and the hardware pays.

The SA/12e answers with light. In its optical bias system a photo-isolator carries the control information, so the circuit can govern current and check thermal drift without an electrical connection that might bring interference into the signal path. Temperature sensors report to the same circuit.

The mechanical half of the answer is heavier. Output transistors mount directly to solid aluminium plates 18mm thick, which work with large finned heatsinks in a two-stage air-cooling arrangement. Plates of that thickness draw heat away quickly but change temperature slowly. Both properties suit a bias servo, which prefers a target that does not jump. If matters go too far regardless, internal temperature detection shuts the amplifier down.

Feeding all this are two 1,200W toroidal transformers and 216,000µF of total capacitance (*Stereophile* gave 250,000µF), with instantaneous delivery of about twice the rated figure.

Power consumption is officially 480W, while forum reports put idle draw at about 1,000W for the pair. If the 480W applies to each chassis, two make 960W, and the accounts agree. A second sum agrees less well. A conventional fixed-bias, push-pull Class A stage cannot exceed 50% efficiency, so holding 275W entirely in Class A would call for at least 550W before any losses elsewhere. Threshold published both the Class A description and the 480W figure without saying where, or whether, the amplifier leaves Class A into 8 ohms. A buyer paying for the bias should know that the question is open.

The room will notice the heat either way. Owners name it as the main issue, and a pair idling near a kilowatt asks for ventilation, a suitable mains circuit and some thought about summer.

The supply carries a caveat of its own. Large capacitor banks age, and reviewer Jeff Fritz advised that units 15 years old or more will need new filter capacitors, a cost to be counted in the purchase. Production ran from 1989 to 1995, according to a Threshold historical product list, so every example has long since passed that line. Ask what has been replaced, and by whom. Then ask for the invoice.

## Same Chassis, Different Answer

The SA/12e has a near relative that shows what else could be done with the same metal. The S/1600e shares its chassis and its component count, including 64 output transistors per channel, but runs in Class AB and delivers one horsepower, about 750W, into 8 ohms.

The difference lies in how those transistors are employed. The S/1600e bridges its output and favours voltage swing. The SA/12e runs its devices in parallel and spends the hardware on a higher Class A bias, to which forum members attribute its sweeter sound.

The parallel arrangement has a clear logic. Many devices share the current, so each works over a smaller part of its range and carries a smaller share of the heat. Bridging buys voltage, but each half then sees what amounts to half the load impedance.

Owners tempted to have both should be careful. Turning an SA/12e into something with S/1600e figures takes more than a bias adjustment, and may call for different transformers and parts rated for higher voltage.

![The black brushed front of the Threshold SA/12e with a silver name plate and a silver strip holding the gold logo and the switch](../../assets/photos/fade-threshold-sa-12e-front.webp)

*Black brushed aluminium, a silver name plate, and a silver strip that carries the gold logo and the switch. Photo: dastereo.ru.*

The SA/12e topped the e series of Stasis amplifiers, at $14,400 a pair in the United States in 1990 and ¥2,000,000 per unit in Japan. Many regard it as the classic Threshold to own. Some forum members call it the culmination of the SA line and probably the best of the Stasis designs.

Not everyone agrees. One forum member recalls magazine tests that found the 12e not the most convincing-sounding of the SA series, and draws the lesson that scaling a design to higher output does not guarantee better sound.

The objection has engineering weight. More output devices mean more capacitance for the preceding circuitry to drive, more parts to match and more heat to hold steady. A larger amplifier gains voltage and current. It does not automatically gain anything at one watt, where much listening happens, and a smaller sibling may get there with fewer complications.

Against that, Stereophile's measurements show no obvious penalty for size. Nor can they settle a preference between two relatives. Anyone able to compare an SA/12e with a smaller SA on the same loudspeakers, at matched levels, should do so before assuming that the biggest model is the best expression of the idea.

## What It Costs to Keep One

Thomas J. Norton, writing for Stereophile, drove PSB Stratus Gold loudspeakers and preferred the SA/12e to the Krell KSA-250, the Forte Models 4 and 5, and the Sumo Andromeda II, citing its sweeter top end and its control of the bass.

The Krell came closest to an argument. It produced a bit more low-bass energy, yet with no better tautness, extension or control, so the extra weight brought no extra definition. The Threshold's low output impedance and large supply offer a reasonable account of its grip. They do not explain why its treble sounded sweeter, and I will not pretend they do.

The Forte Model 4, at 50W per channel in Class A, and Model 5, at 100W in Class AB, proved considerably less dynamic and could not do justice to the Stratus Gold's low end. Arithmetic explains some of that: an amplifier with 275W in hand reaches clipping much later.

The Sumo is the more revealing case, because it had the power. It still could not equal the subjective bass potency of the SA/12e. Norton found it more laid-back, less sweet and more clinical at the top, and missed some of the Threshold's spacious three-dimensionality. Wattage alone, then, did not decide the matter.

Fritz, using B&W 803 Diamonds, heard a large soundstage with full three-dimensional images, and described utter smoothness and liquidity with a golden, roundish tone. Those words suggest contours gently rounded rather than sharply drawn, and his comparison with a Krell FPB 600 points the same way. He gave the Krell slightly more transparency across the audioband, greater control at the frequency extremes and rock-solid bass. Buyers who want the firmest hold on the bottom octave, or the clearest view into a mix, should read that comparison twice.

Difficult loads have drawn owners too. One bought a pair for Infinity Kappa 9s, attracted by the current rating.

Then the pair has to be carried in. Each monoblock weighs 59kg, or 130 pounds, and measures 483mm wide, 222mm high and 705mm deep. Rene Besne drew the industrial design; the person moving it will attend mostly to the depth and the mass. One owner, contemplating shelves, joked about needing a chiropractor. Use two people and check the shelf rating, or choose a floor stand with open space around it.

Sixty-four output transistors share the work, and they can still fail. One owner found an upper 15023 and its complementary lower 15022 blown, along with a rail diode, and rail fuses that kept blowing, in an amplifier he said had never been stressed. One case does not establish a pattern, but it does show that gentle treatment offers no guarantee. Find a competent technician before you find the amplifier.

You may have time. The SA/12e is very rare on the used market, and pairs are hard to track down.

When one does surface, the advertisement may be worth reading closely. One seller, who had run his with Quad ESL 2912 electrostatics, reported that the SA/12e had made him lose interest in valve amplifiers. That is high praise from the owner of a loudspeaker so often paired with valves, and it deserves the usual discount for a man with something to sell. But it leaves a question no measurement will answer. The amplifier had ended his curiosity about the alternatives, and he was letting it go.
