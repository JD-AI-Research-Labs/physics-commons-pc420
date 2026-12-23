# Uniform alias and a two-width transport bound

## 1. An exact alias in the uniform current

Let the field along the stacking axis be spatially uniform and prescribed inside the sample. Let $d$ be the plane spacing and $e>0$ the elementary charge. Put

$$u(t)=(ed/\hbar)\int_0^t E_z(s)\,ds.$$

Take a Josephson junction with initial phase zero, no extra chemical-potential bias and constant amplitude over the probe interval. In a consistent direction convention its current density is $J_c\sin(2u)$. A common background can be added to both models.

For a normal counterexample take an unpaired, single-band gas with
$\epsilon(\mathbf k)=\epsilon_\parallel(\mathbf k_\parallel)-2t_2\cos(2k_zd)$,
$t_2>0$. This limit allows hopping between every other layer. Neglect collisions and interband transitions during the probe. The acceleration law for charge $-e$ gives $k_z(t)d=k_z(0)d-u(t)$. The group velocity is $(4dt_2/\hbar)\sin(2k_zd)$. For an initially even distribution in $k_z$, of density $n$, averaging the charge current gives

$$j_z(t)=(4endt_2/\hbar)\langle\cos(2k_z(0)d)\rangle\sin(2u(t)).$$

Take a population weighted toward band minima so the prefactor is positive. Matching $J_c$ to this value gives identical currents for every waveform in this model, including any harmonic or pulse sequence. A longer but finite normal relaxation time only approximates this equality. If a fraction $r$ scatters at least once, the difference from ballistic current is at most $2r$ times $4endt_2/\hbar$ for carriers remaining in the band, by bounding their velocities before and after scattering. This construction needs neither superconducting order nor long-range phase rigidity. It does require a special dispersion. Independent evidence excluding such hopping or bounding the available spectral weight would constrain it.

## 2. A contrasting measurement in real space

Now work in linear response about a homogeneous, quasi-static state. Let the probe vary within the planes and be uniform through the sampled depth. Use a short electric impulse along $z$, with lateral amplitude
$g_\sigma(\mathbf r)=\exp(-|\mathbf r|^2/(2\sigma^2))$.
Project the delayed current onto the same profile and divide by $\int g_\sigma^2$ and the impulse strength. Finally divide by the positive, uniform response at that delay $\tau$. Use the internal field and induced material current after removing backgrounds and propagation effects. A time-resolved reconstruction from calibrated pulses can replace an ideal impulse.

Assume a local component of normalized weight $f$ that preserves the profile. A rigid transverse London response is one possible realization: for a wave vector in the plane, a c-axis vector potential is transverse and a local London kernel produces no lateral transport of the profile. This approximation requires independent control of phase relaxation and spatial dispersion.

Model the rest by a nonnegative distribution of ballistic in-plane velocities. For example, linearize the collisionless Boltzmann equation about a decreasing energy distribution. The impulse creates a perturbation proportional to $-e v_z(-\partial_\epsilon n_0)g_\sigma$. Free streaming translates it by $\mathbf v_\parallel\tau$. Multiplication by $-e v_z$ gives positive weights proportional to $e^2 v_z^2(-\partial_\epsilon n_0)$. The magnetic force on the unperturbed energy distribution vanishes because it is perpendicular to velocity. A positive velocity-dependent survival factor is allowed if scattering removes the perturbed current without repopulating it. The normalized measure is weighted by **current response**, not particle count.

Completing the square gives the projection factor

$$X=\frac{\int g_\sigma(\mathbf r)g_\sigma(\mathbf r-\mathbf v_\parallel\tau)\,d^2r}{\int g_\sigma^2\,d^2r}=\exp[-|\mathbf v_\parallel|^2\tau^2/(4\sigma^2)].$$

At widths $\sigma$ and $\sigma/\sqrt{2}$ the two measured ratios are $m_1=\mathbb E X$ and $m_2=\mathbb E X^2$ for the same mixture, assigning $X=1$ to the local part. No angular symmetry is required. The pump, delay, depth profile and normalization must be common. Changing the spot must not change the prepared state.

## 3. Sharp bounds with an independent normal speed range

Suppose normal response lies in $0\le b\le X\le a<1$, from upper and lower bounds on in-plane speed respectively. For compatible moments with $m_1<1$ the sharp bounds over positive mixtures are

$$\max\left(0,\frac{m_2-(a+b)m_1+ab}{(1-a)(1-b)}\right)
\le f\le
\frac{m_2-m_1^2}{1-2m_1+m_2}.$$

The lower polynomial $(X-a)(X-b)$ is nonpositive on the normal interval and equals $(1-a)(1-b)$ on the local point. For the upper bound apply Cauchy–Schwarz to $1-X$ on the normal part. If $m_1=1$, compatibility forces $m_2=f=1$.

To see sharpness, subtract a proposed atom $f<1$. The remaining normalized mean and second moment are $u=(m_1-f)/(1-f)$ and $v=(m_2-f)/(1-f)$. A probability on $[b,a]$ exists exactly when $u^2\le v\le(a+b)u-ab$. Indeed these inequalities force $u\in[b,a]$. Mix the atom at $u$ with a distribution on the two endpoints having that same mean. This sweeps the entire second-moment interval. For $b=a$ take the single point. Substitution gives exactly the displayed bounds. Reject incompatible data, including an empty interval or moments outside $0\le m_1\le1$. Sharpness concerns this transport class, not a particular crystal band structure.

With absolute errors $\delta_1,\delta_2$ in the ratios, subtract $\delta_2+(a+b)\delta_1$ from the lower numerator. Allow also a fraction $p$ of total response from normal carriers outside the speed range. On $[0,1]$ the polynomial is at most $M=\max(ab,(1-a)(1-b))$ by convexity. Subtract $pM$ as well, then divide and clip below at zero. This last correction requires even the outliers to obey the two-moment transport law. Other deviations need their own error bounds.

## 4. A design example and a failure mode

Choose $b=1/10$, $a=1/2$, $m_1=3/5$, $m_2=9/20$. One width alone allows $f$ as low as $1/5$. Both widths require $14/45\le f\le9/25$. The lower endpoint uses masses $5/36,11/20,14/45$ at $1/10,1/2,1$. The upper uses $16/25,9/25$ at $3/8,1$. Errors of 0.01 in each ratio and $p=0.10$ still give $f\ge79/450$. For $\sigma=100$ nm and $\tau=2$ ps the assumed speed interval runs from about 83 to 152 km/s. These are illustrative requirements, not measured properties or a claim that the necessary resolution has been achieved.

Without a speed constraint the same ratios arise from equal normal weights at $X=0.3$ and $0.9$, with **zero** local part. Slow states with large c-axis matrix elements therefore matter disproportionately. Independent calibration must constrain their response weight under the pump. An in-plane average speed alone is insufficient.

The protocol can reject a specified ballistic hypothesis. A nonzero local fraction may also arise from localized or incoherent normal dynamics. Multiple scattering, a signed pump-minus-reference signal, spatially nonuniform excitation, uncorrected fields or fluctuating phase dynamics can invalidate the inference. Establishing phase coherence would require additional evidence, for example a calibrated transverse magnetic response and a model excluding other local channels.
