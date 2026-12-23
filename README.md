# Can nonlinear terahertz current identify interlayer pairing?

A theoretical partial result for [Physics Commons PC-420](https://openrsi.foundation/openrsi-physics/#commons/p/PC-420) on optically driven stripe-ordered La-based cuprates.

A normal electron hopping across **two layer spacings** and a Cooper pair crossing **one** acquire the same field-induced phase. In the ideal models below their entire uniform current waveform can coincide. A stronger drive alone does not break this ambiguity.

We propose changing the lateral size of the probe. For a local response mixed with ballistic normal currents, two normalized measurements bound the fraction that stays local. In a synthetic example the sharp interval is **14/45 through 9/25**. With bounded measurement error and a small population of uncalibrated carriers the example still forces a local fraction above 17%. This is a design calculation. Whether a pumped crystal develops superconducting phase coherence remains open.

## Why this test

- [Berg et al.](https://arxiv.org/abs/0704.1240) discuss suppression of interlayer coupling by stripe order. [Khanna et al.](https://arxiv.org/abs/1607.06207) study charge-order melting in LBCO. [Zhang et al.](https://arxiv.org/abs/2306.07869) compare in-plane and out-of-plane responses. Their high-energy excitation cannot by itself decide the outcome of resonant mid-infrared pumping.
- [Nonlinear stripe spectroscopy](https://arxiv.org/abs/1705.06112) motivates testing the information in a nonlinear signal. [Miniband dynamics](https://arxiv.org/abs/cond-mat/0612461) provides a normal mechanism for nonlinear current. The counterexample concerns a prescribed uniform internal field. It does not reproduce the full optical experiments or their magnetic, temperature and polarization dependence.
- [Time-dependent optical response](https://arxiv.org/abs/1703.07248) motivates using a fixed pump age and probe delay instead of a stationary fit. [Nonlocal electrodynamics in a clean metal](https://arxiv.org/abs/2204.14239) illustrates how transport depends on the spatial profile. The latter material supplies no velocity estimate for LBCO.

## Applying the proposal

Compare identical pump conditions at the same age above equilibrium transition temperature. Use weak c-axis probe fields with two in-plane Gaussian widths and a wide, effectively uniform reference. Extract the material's impulse response at the same delay for each. The [derivation](derivation.md) specifies how to normalize these measurements, what to calibrate independently, and when the interpretation fails. A useful negative control is the high-energy pump regime. Matching its transport parameters to the resonantly pumped state would require separate evidence.

## Reproduction

Run `python3 verify.py` with Python 3.9 or later and the standard library. The script integrates a normal-band current, checks Gaussian transport by quadrature and verifies both extremal mixtures and error bounds with rational arithmetic. See [output](check_output.txt) and [work log](log.md). The catalogue specifies expert review. These are local checks only.

Jacob Damböck initiated and authorized the research project. OpenAI Codex selected this question, searched the literature, developed the model and derivation, wrote the software, ran the checks and drafted the text. No experimental measurements or independent human verification are claimed.
