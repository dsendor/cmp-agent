A. Must address

1. The random-singlet identification, the paper's most novel claim, rests on one ill-posed analysis and an unjustified mapping from spectral weight to correlation length. Everything about the RS state comes from splitting M(t) into two components with ILTA under Tikhonov regularization (Fig. 3c–d). ILTA is known to be ill-posed. The weight and position of a minor peak can depend on the regularization parameter, the noise and the time window. The main text gives no regularization parameter, no test of sensitivity to it, and no error bars on w₂ (Fig. 3d has none). The paper defers to Supplementary Sec. S3, which I could not check. The step "w₂ directly reflects the growth of the thermal correlation length ξ" (p. 4) is asserted, not derived. w₂ is the fraction of probed protons that relax slowly. The paper gives no argument why that fraction should scale linearly with a correlation length rather than, for example, with the density of singlets formed below T. The comparison with QMC (Fig. 3e) shows only that both quantities are logarithmic in T. It does not compare amplitudes or prefactors. The log fit spans about one decade (0.03–0.4 K) with about 7 points. T₀ ≈ 0.4 K is essentially where w₂ starts, and points above it sit at w₂ = 0. The extrapolation "w₂ → 1 at ≈ 8 mK" goes well beyond the data. The paper does not show that 1/T₁s ∝ T is a specific prediction of RS theory. It cites no theory, and no RS calculation of 1/T₁ is shown. The QMC computes ξ, not 1/T₁. Alternative explanations get no discussion: relaxation near chain ends, impurities or paramagnetic defects, or water/benzoate protons with different hyperfine couplings. On that last point, the P₅ line is assigned to "either the H(3) site … or protons in the benzoate groups" (p. 2), so it may be a composite line. A single component above 0.4 K argues somewhat against a simple overlap of lines. The source and strength of the "weak quenched disorder" are never characterized independently. ΔJ/J ≈ 0.2 in the QMC is a chosen input, not a measured quantity. The paper also stresses a "high-quality single crystal" while making disorder the central physics. The RS phase is formally a zero-field concept. The data are at 0.2 T, and the argument that this still allows RS behaviour (Discussion) is qualitative. Together these mean the RS claim is plausible but not established at the level the text asserts ("unambiguously identified", "first direct NMR evidence").

2. Extracting the gap from K_n with an activated fit conflicts with the paper's own interpretation of K_n. The gap from K_n comes from fitting K_n = a·e^{−Δ/k_BT} + b (Fig. 4b). Yet the tanTRG result (Fig. 4e) and the text say the low-T upturn in K_n is "dominated by the field-induced staggered magnetization". That is an order-parameter-like quantity that grows on cooling. It is not obviously a thermally activated population. Why an activated form describes the staggered contribution, and why that Δ should equal the soliton gap, is not explained. The agreement with C_P, INS and 1/T₁ gaps (Fig. 4d) is reassuring, which is why this is not fatal. The 1/T₁ gaps alone carry the soliton result more cleanly. Note also that the solid line Δ = 1.85 J (h/J)^{2/3} is described as both "a fit" (caption) and a "theoretical formula" from Ref. [29]. It should be stated whether any parameter was fitted.

C. Minor

3. The spinon and soliton findings largely confirm known physics: Dender et al. 1997 (INS/C_P gaps), Oshikawa–Affleck and Essler (sine-Gordon), and ¹³C NMR on a related chain (Ref. [43]). The abstract's "identify and characterize all three excitation types" and the closing claim of a "unique experimental platform" should make clearer which parts are new. In my reading, that is the NMR gap data and the slow-relaxation channel.

4. Fig. 3b: the "nearly constant" 1/T₁f at 0.2 T varies visibly and drops below about 0.3 K. Expected logarithmic corrections for the Heisenberg chain (η = 1 with log corrections) are not discussed.

5. The field is said to be "slightly off" the b-axis (p. 2), inferred from the number of lines. The misalignment angle is not quantified. It matters because the staggered field (and so the gap) depends on orientation.

6. The fast/slow decomposition below 0.1 K uses a double exponential (Fig. 3a) as well as ILTA. Whether the two methods agree is not shown in the main text.

7. The hyperfine coupling is assumed to be purely dipolar at H(1) for the tanTRG H_hf (p. 5). This is untested, and Fig. 4e is in arbitrary units, so only qualitative agreement is shown.

8. Data are "available upon request". No code, ILTA scripts, QMC or tanTRG inputs are released. Only one sample was measured, with no sample-to-sample check.

9. Fig. 1 is a schematic "phase diagram" whose boundaries are not drawn from data points. It should be labelled as a crossover sketch.

10. The explanation of the earlier T^{−0.25} result [28] (temperature range, field, polycrystal) is speculative and not tested.

11. Error bars are missing or not described for w₂ (Fig. 3d) and for the gap values from the K_n fits (Fig. 4d).

12. There are no repeated-run or variance statistics.

13. The paper also leans heavily on the supplement.
