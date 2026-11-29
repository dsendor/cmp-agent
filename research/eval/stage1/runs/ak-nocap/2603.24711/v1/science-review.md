A. Must address

1. The d-wave interpretation of the YBCO data goes well beyond the evidence. The abstract says the gradual suppression "reflect[s] its d-wave symmetry". The Summary says the method offers "a new approach to probing the gap symmetry". The evidence is: one YBCO device at one temperature (50 K ≈ 0.59 T_c; Fig. 4c,d, Fig. S13); no d-wave calculation of any kind (the theory in SI S10 is s-wave only); no control that separates gap anisotropy from other causes of a smeared transition. Several such causes are plausible and not discussed: the YBCO resistive transition itself is broad (Fig. S10b, roughly 83–90 K), which points to inhomogeneity; twin or grain boundaries and weak links (the authors themselves invoke phase-slip dynamics in non-monocrystalline films, p. 10, ref. 26), while crystallinity is supported only by XRD (Fig. S2); a larger normal-state dissipation and heating budget; the 2.5× greater film thickness. There is also a theoretical point the paper does not address (this is my inference, not something the paper shows). Clean d-wave theory (nonlinear Meissner effect) still gives a finite maximum supercurrent as a function of superfluid momentum. So the statement that J_c* "is not a well-defined quantity" in d-wave superconductors (p. 10) needs either a calculation or a citation. As it stands, the YBCO result is an interesting observation, but the symmetry attribution is a hypothesis.

2. The "excellent agreement" with microscopic theory is less constraining than presented. (a) The analytic estimate (Fig. 5a, Eq. 9). It uses J_c* = 2ħe n_s/(πmξ), together with an empirical two-fluid form λ(T) ∝ [1−(T/T_c)^4]^(-1/2) and an interpolation formula for ξ(T) (Eqs. 10–11). Written in terms of Φ0, this is ≈ Φ0/(π² μ0 λ² ξ). The standard Ginzburg–Landau depairing current is Φ0/(3√3 π μ0 λ² ξ), which is about 1.6 times smaller. This is my own arithmetic, not a comparison the paper makes. The agreement in Fig. 5a therefore depends on an O(1) prefactor that the paper does not justify. Neither the data nor the curve carries error bars. (b) The Usadel simulation (Fig. 5b, S20). The Dynes broadening is chosen "to guarantee numerical convergence and to reproduce the experimental results" (main text p. 11; set to 8% of T_c^BCS in SI p. 30). The normal-state resistivity is fitted to the transmittance above T_c. So at least one parameter is tuned against the same data. (c) The tDGL comparison. tDGL is given the microscopically predicted J_c* as input (SI S10.2). It therefore tests only the shape of the transition, not the threshold. The claim in the abstract that J_c* is "well described by microscopic dynamics based on BCS theory" is reasonable for the sharpness of the NbN transition. It is weaker as a quantitative test of the magnitude. "Excellent agreement" and "This consistency further confirms…" (pp. 10–11) are stronger than a comparison involving a tuned parameter and an O(1) prefactor allows.

3. The absolute current scale and its uncertainty are not established well enough to support the quantitative headline (J_c* = 2.2 J_c). Peak currents come from Eq. (1) (SI S5). It includes a factor 1.414 attributed to "correlation" between the pulse and the switch response, and a factor 0.85 based on an assumed ~30% reflection taken from an earlier paper. The one independent check is the shift of the transition under a DC bias of 19.25 mA, compared with an observed shift of ~19.45 mA (Fig. S12). This is a useful consistency test, but it is a single point at one temperature. No uncertainty is given for J_c*, J_c, or the J_c*/J_c ratio. No device-to-device reproducibility is reported: one NbN device and one YBCO device are shown (SI S3, S4).

4. Alternatives to depairing within the pulse are argued rather than tested. The case against vortices rests on an order-of-magnitude bound on vortex velocity (p. 9). The case for adiabatic order-parameter dynamics rests on agreement with the equilibrium theory, which is partly circular (SI p. 31). No control separates the following mechanisms on the picosecond scale: edge vortex entry or phase slips in a 10 µm wide strip; nonequilibrium quasiparticle generation; heating within the pulse. Possible controls would be a width dependence, pulse-duration dependence, or a repetition-rate or fluence check. The YBCO interpretation and the quantitative theory claims are where the conclusions outrun the data.

C. Minor

5. Missing: data or code availability, including for the Usadel and tDGL solvers.

6. Missing: laser parameters beyond the 515 nm wavelength (fluence, repetition rate, switch bias values). Reproducing the exact numbers would require details that are not given.

7. J_c* is called "intrinsic" and "thermodynamic" throughout, but the operational definition (a local maximum of J_T,peak) is introduced only in Section 3.

8. Fig. 1b is schematic but reads like data.

9. Key quantitative steps (Eq. 1 factors, the Dynes tuning) appear only in the SI.

10. "J_c* >> J_c" (abstract). The measured ratio is 2.2 at 7 K (Fig. 4a). It reaches about 10× only near 0.8 T_c (p. 10), where J_c itself is small. ">>" is mild overstatement at the headline temperature.

11. The title's general claim about "type-II superconductors" rests on two films.

12. Typos: "FHMW" (p. 5 and SI), "normal sate" (p. 3), "Lorenz force" (p. 3), "Meaurement" (Fig. S6a), "electron change" (SI S8.2).

13. The SI cross-references are wrong in places. "As shown in Fig. S4b, the critical current value…" should point to Fig. S6b. "Fig. 10b" should be Fig. S10b.

14. In Fig. S9a the y-axis is labelled R_Sample, but the curve is the device resistance.

15. Notation is inconsistent: the Pearl-length thickness is written d in S8.3 and t in S10.1. The ξ(T) interpolation in Eq. 11 is unreferenced beyond Tinkham.

16. YBCO reference traces are taken at 40 K (Fig. S13b) and at 50 K (Fig. 4c, S13c). The temperature for the kinetic-inductance fit (40 K) differs from the temperature of the depairing data (50 K).

17. Fig. 5a and Figs. 4 and S14 have no error bars. The threshold-extraction procedure (dashed lines in Fig. S14d) is not specified.

18. Some references are incomplete or malformed: main-text ref. 31 (Gor'kov) has no journal; SI ref. 4 contains raw LaTeX.

19. Eq. (1) gives the factor √2 as 1.414 with only a qualitative justification.
