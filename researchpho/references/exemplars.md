# Design principles and exemplar library

ResearchPhO exams are learning material, not a competition. The IPhO/APhO format keeps the quality high; the 5-hour
limit and any ranking are optional. What decides the quality of a problem is what it teaches and how. This file
collects the design principles that make the best IPhO and APhO problems teach well, the techniques they use to
bring research-level physics within reach, and a library of exemplars to compare new problems with.

Links point to official booklets or to public mirrors of the official English versions. The library stores links and
our own analysis only; it does not copy problem texts.

## Design principles

| # | Principle | Rule in ResearchPhO | Exemplar |
| --- | --- | --- | --- |
| D1 | **Story hook** | The introduction opens with a real object, device or phenomenon and an open question about it. The hook reaches every part: each part uses it or is bridged to it (section "Hook reach"). | IPhO 2025 T2: a clock wound by changes of atmospheric pressure, built in 1765; nobody knows whether it ever ran |
| D2 | **Real data at the centre** | For a paper source, a late part reads the paper's data (a figure or a table) with the model built in the earlier parts. | IPhO 2018 T1: the LIGO strain signal of GW150914; APhO 2019 Q2: brightness and spectral changes of jet knots |
| D3 | **Landing number** | Every problem lands on a number that the solutions compare with the source or with the frontier value. | IPhO 2018 T1: Newtonian mechanics with radiation reaction gives about 69 solar masses, close to the full general-relativity estimate |
| D4 | **Targeted misconception** | Every problem defeats at least one common misconception: the intuitive answer fails, and the problem shows why. | IPhO 2019 T2: water in a microwave oven is heated by dielectric absorption, not by an absorption line |
| D5 | **Reduction** | Physics beyond the reader is replaced by a solvable proxy, and the solutions name the replacement (techniques below). | IPhO 2023 T2: the Shapiro delay with special relativity only; IPhO 2023 T3: the Cheerios effect with two floating rods |
| D6 | **Let the reader model** | At most half of each problem's questions say "show that"; every problem has at least one estimation, scaling or open-modelling question. | IPhO 2012: short problems where building the model is the hard part; IPhO 2022 T3: scaling laws |
| D7 | **Design commentary** | The solutions end each problem with a short commentary: the hook and its reach, the landing number and its comparison, the misconception, the reduction, the data. | Authors' slides for IPhO 2016 T3 and IPhO 2019 T2 |

Keep every step reachable. A step that almost no reader can enter teaches nothing: at IPhO 2025 nearly a hundred
contestants scored zero on the clock problem. Give a hard step an entry point, such as a `\hint`, a given
intermediate result, or a partial-credit route.

## Hook reach (D1)

A hook that the problem leaves after its first parts makes the reader ask what the story has to do with the rest.
Decide, part by part, how each part is related to the hook:

- **used**: the part is about the hook's object. At least one of its questions asks something about that object or
  reads its data; cite that question.
- **bridged**: the part treats another object. Its first paragraph then contains a bridge sentence that states how
  this object is related to the hook's, as an equation where one exists.

Example. Hook: a glass sphere cooled to the ground state of its trap, which is one harmonic oscillator. Parts A
and B compute the propagator and the correlation functions of that oscillator and land on its zero-point spread:
used. Parts C and D draw Feynman diagrams of a field: bridged. The bridge sentence gives the relation: "A free
field is one such oscillator for each wave vector k, with frequency omega_k = (k^2 + m^2)^(1/2); its propagator is
the sum of theirs, Delta(x - y) = int d^3k/(2 pi)^3 exp[i k.(x - y)] G_{omega_k}(t - t')." The first version of
that exam said only that "a quantum field is a collection of such oscillators", and a reader asked what the sphere
had to do with the diagrams.

Rules:

1. Every part is used or bridged.
2. At least two questions use the hook, and at least as many parts use it as are only bridged. Otherwise choose a
   hook that is closer to the problem.
3. The bridge sentence stands in the question paper, where the part begins. A remark in the solutions comes too
   late for the reader.
4. The design commentary states the reach in one sentence, which the checker reads:
   `\emph{Hook reach}: used in A.4 and B.4; bridged in Parts C and D (a free field is one such oscillator for each wave vector).`
   Before the word "bridged" stand the questions that use the hook; after it, the parts that are bridged. Remarks
   go in round brackets.

## Reduction techniques (D5)

1. **Lower the theory**: special relativity with one given formula instead of general relativity; a single mode, a
   two-level system or an atom without hopping instead of a field theory.
2. **Lower the dimension**: a three-dimensional meniscus problem becomes two floating rods.
3. **Mechanical analogue**: Landau's theory of phase transitions becomes a bead on a rotating ring.
4. **Linearize or caricature**: a linear model of a thyristor; two caricatures that bracket a hard problem, each
   exact in one limit.
5. **Scaling and limits**: extract an exponent or an order of magnitude instead of a full solution.
6. **Given result**: state one result without derivation under "Useful information" (S3) and build on it.
7. **One step of a large facility**: from the LHC, only the accelerating gap and the time-of-flight identification.

## Exemplar library

| Year, problem | Story | What makes it work | Principles | Links |
| --- | --- | --- | --- | --- |
| IPhO 2012 (Estonia) T1-T3: Focus on sketches; Kelvin water dropper; Protostar formation | Three short independent tasks (ballistics to the top of a spherical building, flow around a wing, magnetic straws); an electrostatic generator made of dripping water; the thermodynamics of a collapsing gas cloud | The committee chose shorter, more creative problems that are harder to grade; contestants found that building the model, not the mathematics, was the hard part | D1, D6 | [problems](https://noic.com.br/wp-content/uploads/2023/05/IPhO-2012-Ingles.pdf), [solutions](https://noic.com.br/wp-content/uploads/2023/05/IPhO-2012-Sol.pdf), [proceedings](https://issuu.com/e-ope.ee/docs/ipho2012) |
| IPhO 2016 (Switzerland) T2: Nonlinear dynamics in electric circuits | A linear model of a thyristor gives bistability and oscillations | A device too complex for the syllabus becomes solvable after linearization | D5 | [report](https://pic-pac.cap.ca/index.php/Issues/showpdf/article/v72n4.0-a3519.pdf) |
| IPhO 2016 T3: Large Hadron Collider | Acceleration of protons in the LHC, then particle identification by time of flight | One computable step of a huge facility, with numbers that land on the real machine | D3, D5 | [marking scheme](https://ipho.physics.bme.hu/pdfs/ipho_probs/2016/T3_solution_marking_scheme.pdf), [authors' slides](https://olympiads-xyz-bg.vercel.app/archive/physics/Състезания/IPhO/2016/Theory/3_pres.pdf) |
| IPhO 2018 (Portugal) T1: LIGO-GW150914 | Newtonian orbits, then dissipation by gravitational radiation, then the measured strain signal | Simple mechanics and dimensional analysis on real data give a mass close to the general-relativity estimate and speeds above 0.2 c | D2, D3, D5 | [problem](https://olympiads-xyz-bg.vercel.app/archive/physics/Състезания/IPhO/2018/Theory/1.pdf), [solution](https://ipho.physics.bme.hu/pdfs/ipho_probs/2018/T1_solution.pdf) |
| IPhO 2018 T2: Where is the neutrino? | A collider detector sees everything except one particle | The invisible particle is found from the missing momentum | D1, D2 | [problems](https://noic.com.br/wp-content/uploads/2023/05/IPhO-2018-Ingles.pdf), [solutions](https://noic.com.br/wp-content/uploads/2023/05/IPhO-2018-Sol.pdf) |
| IPhO 2019 (Israel) T1: Zero-length springs and slinky coils | A sequence of photographs of a falling slinky | The figure carries the information: collapse time and dissipated heat are read from it | D1, D2 | [problems](https://noic.com.br/wp-content/uploads/2023/05/IPhO-2019-Ingles.pdf), [solutions](https://noic.com.br/wp-content/uploads/2023/05/IPhO-2019-Sol.pdf) |
| IPhO 2019 T2: The physics of a microwave oven | The magnetron that generates the microwaves, then their absorption in pure and salt water | Estimates of the working parameters of a household device; the misconception about absorption lines is overturned | D1, D3, D4 | [solution](https://ipho.physics.bme.hu/pdfs/ipho_probs/2019/T2_solution.pdf), [authors' slides](https://olympiads-xyz-bg.vercel.app/archive/physics/Състезания/IPhO/2019/Theory/2_pres.pdf) |
| IPhO 2022 (Switzerland, online) T3: Scaling laws | A whole problem built on scaling relations | Dimensional analysis as the main tool, not a side remark | D6 | [analysis (Chinese)](https://www.sciopen.com/local/article_pdf/10.26599/PHYS.2023.9320618.pdf) |
| IPhO 2023 (Japan) T1: Characterization of soil colloids | Brownian motion and Perrin's experiment, ending with the coagulation of colloids used to purify drinking water | A classic experiment leads to an everyday technology | D1, D3 | [problems](https://noic.com.br/wp-content/uploads/2023/07/IPhO-2023-Ingles.pdf), [chair's account](https://www.actaphys.uj.edu.pl/S/17/7-A5/pdf) |
| IPhO 2023 T2: Neutron stars | From the nuclear mass formula to the stability of neutron stars, ending with the Shapiro delay of a pulsar | The relativistic delay is made solvable with special relativity, without general relativity | D3, D5 | as above |
| IPhO 2023 T3: The Cheerios effect | Objects floating on water attract each other | The problem is reduced to two long floating rods, a two-dimensional problem within the syllabus; adapted from an AJP paper | D1, D5 | as above |
| IPhO 2025 (France) T1: galaxies | The hyperfine line of hydrogen, original rotation-curve data, hidden mass, MOND and the Tully-Fisher exponent | Original astronomical data are read with a model built in the same problem | D2, D3 | [report with score distributions](https://pic-pac.cap.ca/index.php/Issues/showpdf/article/v81n1.0-a4248.pdf) |
| IPhO 2025 T2: an atmospheric clock | A clock of 1765 wound by changes of atmospheric pressure; how much usable work could it provide? | A historical object with an open question; but the hardest problem of the year, with nearly a hundred zero scores | D1 (and the reachability warning above) | as above |
| IPhO 2025 T3: champagne | Nucleation, growth and rise of bubbles, the sound of bursting, and the cork | An everyday product carries thermodynamics, acoustics and mechanics | D1 | as above |
| APhO 2019 (Australia) Q1: RF reflectometry for spin readout | From a coaxial cable to a single-electron transistor read out by reflected radio waves in a silicon quantum computer | A research technique built from transmission lines, ending in an optimization of the readout circuit | D1, D3, D5 | [proceedings](https://apho2019.asi.edu.au/wp-content/uploads/APhO-2019-Proceedings.pdf) |
| APhO 2019 Q2: X-ray jets from active galactic nuclei | A relativistic fluid model of the Centaurus A jet and synchrotron emission | Ends with a table of observations from a 2019 paper: the reader decides, knot by knot, whether synchrotron cooling or adiabatic expansion explains the dimming, and cites the parts that support the decision | D2, D3 | as above |
| APhO 2019 Q3: Tippe top | A top that turns upside down while it spins | Qualitative energy sketches through five phases, and a conserved quantity (Jellett's integral) found by reasoning | D1, D6 | as above |
| 22nd APhO Q2: a mechanical model of a phase transition | A bead on a rotating ring | Landau's theory of second-order phase transitions becomes a mechanics problem | D5 | [analysis (Chinese)](https://www.sciopen.com/local/article_pdf/10.26599/PHYS.2023.9320203.pdf) |

General sources: the official IPhO archive (<https://www.ipho-new.org/documentations/#Past-IPhO-Problems-and-Solutions>);
R. Hayano, *Nurturing the future stars of physics*, Acta Phys. Pol. B Proc. Suppl. 17, 7-A5 (2024), on how the
IPhO 2023 problems were prepared and calibrated; S. Ivanov's
[archive notes](https://si335.github.io/archive-note_p.pdf), on problems that tell the solver what to do.

## Using the library

1. In step 4, pick for each problem the closest exemplar and write one line on what to borrow (the hook, the data
   finale, the reduction).
2. In step 5, plan per problem: the hook and its reach part by part (D1), the data (D2), the landing number (D3),
   the misconception (D4), the reduction (D5), and the estimation or open-modelling question (D6). Write the
   questions after the plan.
3. In step 6, write the bridge sentence of every bridged part into the question paper.
4. In step 8, write the design commentary (D7) from the plan, with the hook reach, and check that the landing
   number in the solutions matches the plan.
5. `scripts/check_booklets.py` reports, per problem, the share of "show that" questions, the estimation and
   open-modelling questions, whether a design commentary is present, and the hook reach it states.
