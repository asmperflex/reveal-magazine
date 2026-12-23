---
title: "Chicago Built It to Be Opened"
seoTitle: "Sherwood S-7900A review: owners' reports"
brand: "sherwood"
kind: "review"
layout: "poster"
ending: "debate"
next: "feature"
tier: "high"
category: "amplification"
product: "Sherwood S-7900A"
dek: "A receiver that left the way open for whoever would one day have to repair it."
summary: "The S-7900A was the top of Sherwood’s American range in the 1970s: 60 watts a side, a fine tuner and circuit boards that can be reached from both sides. Half a century on, that last feature is the one that counts."
date: "2026-09-17"
updated: "2026-12-23"
readMinutes: 9
price: "$400–500 class / US, 1974"
type: "Stereo AM/FM receiver"
specs: [["Power", "60 W per channel into 8 Ω"], ["Distortion", "0.1%, maker’s figure"], ["Output", "Direct-coupled Darlingtons"], ["Tuner", "Four-gang, FET front end"], ["Extras", "Dynaquad matrix, second tape loop"]]
specSource: "Figures from Sherwood’s period literature. For official information, consult Sherwood."
pros: ["Built to be repaired", "Excellent tuner, by one account"]
cons: ["Hum and failed capacitors are common", "One owner saw flames from the vents"]
pull: "One owner also cites an advertised 270 watts of dynamic power."
sources: [{"label": "AudioKarma: Sherwood receivers", "url": "https://audiokarma.org/forums/threads/sherwood-receivers.862232/page-2"}, {"label": "Steve Hoffman Music Forums: vintage receiver with a modern CD player", "url": "https://forums.stevehoffman.tv/threads/vintage-receiver-limiting-modern-cd-player.809957/"}, {"label": "AudioKarma: a Sherwood S-7900A", "url": "https://audiokarma.org/forums/threads/a-sherwood-s-7900a.722198/#post-9738194"}, {"label": "Vintage Technology Archive: Sherwood S-7900A", "url": "https://vintagetechnologyarchive.com/audio/sherwood/s-7900a/"}, {"label": "Kijiji (Toronto): S-7900A listing", "url": "https://www.kijiji.ca/v-systeme-de-son/city-of-toronto/sherwood-s-7900a-receiver-1974-vintage-top-of-the-line-made-usa/1735783387"}, {"label": "HiFi-Wiki (Germany): Sherwood S-7900 A", "url": "https://hifi-wiki.com/index.php/Sherwood_S-7900_A"}]
image: {"src": "../../assets/photos/fade-sherwood-s-7900a-front.webp", "alt": "The Sherwood S-7900A with its silver front, black dial and blue tuning meter", "fit": "cover", "tone": "graphite", "credit": "philcoradio.com"}
thumb: {"src": "../../assets/photos/fade-sherwood-s-7900a-front.webp", "alt": "The Sherwood S-7900A with its silver front, black dial and blue tuning meter", "fit": "cover", "tone": "graphite"}
pen: "Crossfire"
---

Take off the covers. Top and bottom together weigh about 5 kg, by one owner's account, and that is before any circuit comes into view. Set the metal down somewhere it will not be kicked, keep the screws in a dish, and look. The Sherwood S-7900A was advertised in 1974 against receivers of $400 to $500, and it is now a purchase for someone who owns a soldering iron or knows a person who does.

It is a curious thing for an object made in quantity, boxed, shipped and sold to people who mostly wished to hear the radio and play records, to have been arranged so that both sides of each circuit board could be reached, with side brackets stiffening a thick steel chassis around them, as though the makers took it for granted that one day somebody would come in with an iron and a meter and would need room to work. Who they imagined that person to be, a dealer's technician, a neighbourhood repairman, a patient owner at a kitchen table, the receiver does not say. It only leaves the way open, and assumes that whoever arrives will find a replacement for whatever has failed.

## The Chassis as Argument

The Sherwood S-7900A dates from the middle of the 1970s, roughly 1973 to 1975. It was built in Chicago and sat at the top of the company's mass-market line beside the S-8900A, its FM-only sibling. The S-7900A is, as one owner puts it, the same receiver with AM added.

Its case for itself was physical. Sherwood advertised ruggedness and serviceability, and a 1974–75 campaign addressed buyers who could not stretch to the price of the most advanced equipment. That is a modest thing to promise. It does not tell the customer that he is buying the best; it tells him that he is buying something that will take handling, and that can be put right.

The steel does more than protect. The output transistors are mounted to the rear of the chassis, which serves as their heatsink, so the metal that holds the receiver together also carries heat away from the hardest-working parts inside it. There is economy in this, and a consequence for the bench: the output devices live where they can be found.

One forum member has described the build as American, tough as nails but rough around the edges. Both halves of the remark deserve to be kept. A thick steel frame makes no promise about the potentiometer bolted to it, and the S-7900A's later troubles tend to begin with the smaller parts.

Sherwood never developed the brand cachet it deserved. It lacked, in one enthusiast's view, the marketing capital of Sansui, Sony, Kenwood and Pioneer, and its receivers remain comparatively cheap on the used market as a result. A low price is pleasant for the buyer. It also tends to decide how much anyone is willing to spend on a repair.

## A Circuit With Few Secrets

The amplifier is direct-coupled at its output, with no capacitor standing between the output stage and the loudspeaker. This removes one large component and whatever it would contribute at the bottom of the band. It also removes a barrier. A fault that puts direct current on the output has a path to the voice coil, and so an electronic protection circuit operates a relay that can break the connection.

That protection circuit holds the one integrated circuit in an otherwise discrete design. The FM tuner has microcircuits of its own, so the description is best read as applying to the amplifier. There, the work is done by separate parts that can be identified, probed and, in principle, exchanged one at a time.

The output transistors are fully complementary Darlingtons in TO-3 cases, each a monolithic part housing a driver and an output device together. Complementary means that the two halves of the waveform are handled by devices of opposite polarity. The Darlington arrangement gives high current gain, so the preceding stage has less to supply. The monolithic construction is tidy, but it has a price: when either half inside the case fails, both must be replaced.

<!-- cut -->

The topology resembles that of Motorola's application note AN483B. There is something plain about this. An application note is a manufacturer of transistors showing its customers one way to use them, and a receiver that keeps close to such a drawing is one whose logic a competent technician can follow. At the input is a differential pair, which compares the incoming signal with a portion of the output. Some units use discrete EN2484 transistors there; others use an MD8003, two NPN devices in one package. A bias transistor, the SJE667, is mounted on the heatsink, where it can sense the temperature of the metal it shares with the outputs. The drivers are RCA1A09 and RCA1A10.

The power supply rests on two large electrolytic capacitors of 7000 µF each, and the amplifier rails sit at about ±44 volts against a specification of ±43.5. Elsewhere electrolytics are few and tantalum capacitors are many. That means fewer parts of the kind that dry out with age, though the two largest are still among them. Tantalums have their own way of failing, often as a short, so the technician exchanges one habit of suspicion for another.

Sherwood claimed 60 watts RMS per channel into 8 ohms from 20 to 20,000 Hz, total harmonic distortion of 0.1 percent and noise at -80 dB. One owner also cites an advertised 270 watts of dynamic power. No independent measurements are available to confirm the power or distortion figures, so a buyer should ask for bench results from the particular receiver on offer. After half a century those would matter more than the brochure in any case.

## What Wears Out First

A receiver can be sound in its frame and fail at the point where a hand touches it. The combined off, on and volume control is notorious. One owner called it the only weak point. Since the control that sets the level also starts the machine, its failure is no small inconvenience.

Other experience suggests that "only" was generous. The bass and treble controls can fail as well; one owner found that the left channel's track material had disintegrated. A crumbled track cannot be coaxed back. The reflex of anyone faced with a noisy control is to reach for a spray can, and here one forum member advises restraint, warning that contact cleaner is itself a way these potentiometers break down. It is a single caution, but it costs little to respect it until the part has been identified.

The supply ages too. The 7000 µF capacitors are old now, and preventive rebuilding is the prudent course. A blown fuse and bad rectifier diodes have also been reported, though in an S-8900A, and they belong to the sibling's history. One S-7900A owner complained of a loud hum from the transformer. Another user, with a channel weak on FM only, was advised to look to the multiplex section, its capacitors and its chips. That is sensible: a fault that appears on one source and not the others has already narrowed the search.

The gravest report concerns fire. One owner heard a hum and afterwards saw flames come from the top vents. He guessed that the protection board was at fault. A guess is what it remains, and one event does not describe a production run. Still, a machine of this age that begins to make a new noise should be switched off and unplugged before anyone theorises about it.

![The S-7900A from above, with its slotted black cover and lit dial](../../assets/photos/fade-sherwood-s-7900a-lid.webp)

*The slotted cover that comes off first. Photo: vintagetechnologyarchive.com.*

Some damage has nothing to do with the circuit. One receiver arrived from shipping with a damaged cabinet and broken mode and function switches, its chassis never fastened to the cabinet at all. So much steel, loose inside a wooden case, is its own hazard. Anyone buying at a distance should ask the seller about those fastenings before the carton is sealed.

All of this would be ordinary if the parts could still be had. Obsolete American transistors such as the RCA1A10 and the SJE667 can be difficult to source, and here the promise of the open chassis meets its limit. Access to both sides of a board is a fine thing when there is something to solder into it. A substitute may be found and made to work, but choosing one asks more of a repairer than replacing like with like. The bias transistor is especially awkward, because its job is tied to where it sits and how it responds to heat.

## What Owners Still Hear

What survives gets a warm report. One owner described the tuner as excellent, and its ingredients give him some support. A four-gang tuning capacitor allows more tuned circuits with which to separate the wanted station from its neighbours. FETs, ceramic filters in the intermediate-frequency stage and FM coils of Sherwood's own making complete the design. These are reasons for a tuner to be good. Whether a given specimen still is depends on its alignment and its age.

The front panel carries the period's interest in four channels: a provision that doubles as a second tape monitor, and a built-in Dynaquad matrix circuit. The matrix has outlasted the fashion that called for it. The extra tape loop remains useful to anyone with a second recorder.

On power, one owner finds that the S-7900A easily keeps up with some receivers rated at 100 watts per channel and has more punch than some of them. The claim is less odd than it looks. In level alone, the step from 60 watts to 100 is only a little over 2 dB, and a drum stroke or a plucked bass string asks for its current in a short burst, which the reservoir capacitors can help to supply between charging pulses. On long, loud passages that advantage fades, and a rating of 60 watts is still a rating of 60 watts.

Others describe plainer satisfactions. One owner ran his through Sansui SP-1500 loudspeakers. Another, using Cerwin Vega R-26s, found both channels great on phono, AM and auxiliary, which is as much a diagnosis as a compliment: two healthy channels, through three different routes into the same amplifier. A further owner said his sounded great dead stock and needed only a dial pointer lamp. Such receivers are the lucky ones, and a buyer should not take their luck as the rule.

![The S-7900A in its walnut-finish case with the blue meter lit](../../assets/photos/fade-sherwood-s-7900a-walnut.webp)

*In its walnut-finish case, with the meter lit above the FM and AM scales. Photo: philcoradio.com.*

The S-7900A is regarded as the last mass-market receiver Sherwood made in the United States before the brand was sold to Inkel in 1980. One owner goes further and calls it probably the last made in the country by anyone. The wider claim is his, and the "probably" should stay attached. Neither version changes what is on the bench.

## The Unadjustable Number

On that bench there is one quantity that cannot be set. The amplifier has no adjustment for DC offset, the small standing voltage that should be close to zero at the loudspeaker terminals. It is determined by how well the components are matched. At the factory this has an evident logic: one control fewer to set, to drift or to be turned by the curious. Decades on, it places the burden on whoever selects the replacement.

Bias is a separate measurement, but it raises a related doubt. It is read across the 0.47 ohm emitter resistors, and one owner found 5.0 mV on the left and about 12 mV on the right. By Ohm's law that is roughly 11 milliamps through one resistor and 26 through the other. A single pair of readings is no verdict on the model, and earlier repairs may have played a part. It does show the two halves of one stereo amplifier idling at noticeably different operating points, which is reason enough to put a meter on both channels before trusting either.

Suppose, then, that a transistor fails, that the original cannot be found, and that a substitute goes in, chosen with care from what is still made. The chassis will admit the iron. The board can be reached from both sides. The relay will, one hopes, do its duty. But the offset will be whatever the new part and its old neighbours make it, and there is no screw to turn. The receiver was built so that someone could open it. It could not arrange what that person would find in the parts drawer.
