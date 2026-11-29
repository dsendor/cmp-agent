A. Must address

1. The central "symmetry-engineering" argument conflicts with the paper's own DFT and, in my reading, with the symmetry of bulk orthorhombic LCMO. CRO interfaces lower LCMO from orthorhombic Pbnm to monoclinic P2₁/m (p. 6, Supp. Fig. 7, Supp. Tables 1–2). That leaves "only one vertical mirror plane (⊥[001]ₒ)", which M ∥ [1̄10]ₒ then breaks "for activating IP-AHE" (p. 7). β_LC is called "a reliable parameter for evaluating the degree of mirror-symmetry breaking" (p. 7), and the abstract says the IP-AHE "unambiguously couples to the CaRuO₃-buffer-induced mirror-symmetry breaking". σ_DFT "remains finite in all the orthorhombic supercells, even for the one with β_LC = 90.0°" (p. 10; Fig. 4i). For an orthorhombic (mmm) crystal, the Hall pseudovector is σ_i = K_ii M_i along the a, b and c axes. With M ∥ [1̄10]ₒ, its projection on the film normal [110]ₒ is proportional to (K_bb − K_aa). That is generically non-zero whenever a ≠ b. Put another way, M ∥ [1̄10]ₒ keeps only m_z·T, which allows a Hall component along [110]ₒ. This simple picture also accounts for the reported angular dependences: cos θ for in-plane rotation of M, and zero for M ∥ [001]ₒ. The monoclinic lowering would then not be needed to activate IP-AHE. It would be at most one structural contribution, alongside the orthorhombic anisotropy that is already present, to tuning its size. The paper should either show why bulk Pbnm with this field orientation forbids the effect, or reframe the mechanism as orthorhombic/octahedral-distortion anisotropy that the CRO thickness tunes. The title, abstract and the "mirror-symmetry breaking" language in the section headings depend on this point.

2. Extrinsic contributions are not excluded quantitatively in the main text, so a signal of a few nΩ·cm cannot yet be attributed to Berry curvature with confidence. ρ_AHE is ≈ 4–5 nΩ·cm (Figs. 1g, 3b,d). Misaligned or tilted magnetization is the obvious competing source. The structural tilt β_LC − 90° is itself 0.03–0.2° (Fig. 4g), so a magnetization slightly tilted out of plane would produce an ordinary AHE that is odd in M and has the same hysteresis. Fig. 1f does not bound this: the out-of-plane control is "negligible", but out of plane is the hard axis and M is far from saturation over the field range shown (Fig. 1c). The conventional AHE coefficient of these films is therefore never measured, and no bound on a tilt contribution follows. The rebuttal sits in the missing supplement: the paper relies on out-of-plane rotation data (Supp. Figs. 15–16), which are not in this PDF. The sign change near 100 K: the paper compares this sign reversal to SrRuO₃ band topology (p. 9, Fig. 4h). That analogy does not rule out a two-channel (CRO + LCMO) origin.

3. The conductivity normalization and the parallel-conduction geometry are not specified, and this affects the key thickness-dependence result. σ_AHE = ρ_AHE/ρ_xx² (p. 8). The text does not say which thickness defines ρ: the LCMO layer only or the whole stack. Both CRO layers are metallic and carry part of the current. As t_CRO goes from 16 to 64 u.c., the total thickness grows by a factor of 2.5 and the CRO current fraction increases. Shunting and dilution therefore change σ_AHE independently of any change in LCMO symmetry. Separately, T_C and M_s also change with t_CRO, which the paper attributes to charge transfer (p. 5, Supp. Fig. 4). With one sample per thickness and seven points (Fig. 4f,g), the shared peak of σ_AHE and β_LC − 90° at 16 u.c. is a correlation. It does not establish that symmetry breaking is the cause.

4. The theory and experiment differ by about two orders of magnitude, and the paper does not discuss this. σ_DFT is 4–9 S·cm⁻¹ (Fig. 4i). The measured σ_AHE is about 0.1 S·cm⁻¹ (≈ 100 mS·cm⁻¹, Fig. 4d,f). The paper calls the DFT "consistent with the experimental trend" (p. 10). The DFT setup adds further uncertainty: a virtual-crystal approximation, a 2×2×2 cell, an unusually large U = 8 eV with J = 2 eV, and β_LC values imposed rather than taken from the measured structures. Under these conditions, agreement in trend alone is weak support. Fig. 4h is labelled in units of 10⁻² S·cm⁻¹ and reads ≈ −100 at 10 K for t_CRO = 16 u.c., which is ≈ 1 S·cm⁻¹. Fig. 4f gives ≈ 0.1 S·cm⁻¹ for the same sample. Either a units label or a value is wrong by a factor of about 10.

C. Minor

5. The gating mechanism is inferred, not shown directly. Assigning the change to CRO protonation rests on a CRO(440) peak shift (Supp. Fig. 24); literature thresholds for gating ruthenates versus manganites (p. 10); DFT for x = 1 H_xCaRuO₃. The paper presents no hydrogen-sensitive probe such as SIMS or NRA. It does not discuss a change in CRO conductivity, and hence in current redistribution, as an alternative cause. The temperature at which V_g was applied, how many ON/OFF cycles were run, and whether the effect survives cycling are not given in the main text or Methods.

6. No statistics. The paper does not say how many samples or Hall bars were measured per condition. σ_AHE has no error bars; only β_LC has them (Fig. 4g). Sample-to-sample variation is not reported.

7. No data or code release. The Data availability statement is truncated: "All data relevant to the conclusions of this study are available from" ends there (p. 16). No code or input files are given for the DFT/Wannier calculations, and the Brillouin-zone integration mesh for the AHC is not stated.

8. Wrong symbol in the Fig. 3 caption. It says "for various ω values" where the angle is φ.

9. Unsupported comparison. "Such a sizable zero-field IP-AHE was rarely observed" (p. 9) is not backed by a quantitative comparison with Refs. 14–18.

10. Temperature range. "Persists up to 200 K" (p. 9, Conclusion) reflects where the measurement stops (Fig. 4h). T_C ≥ 250 K, so this is not the temperature at which the effect disappears.

11. Small editorial slips. The Conclusion begins with a lowercase "we"; the second reference list is headed "Reference"; the "Methods" link for ILG points to a brief section.

12. Overstated language. "Unambiguously" (abstract) and "faithfully reproduces" are stronger than the evidence warrants, given issues 1–2.

13. DFT: partially specified. Missing are the magnetic configuration and how the β_LC = 90.08° and 90.16° structures were built.

14. Not reproducible from the paper alone: current density and measurement frequency, or DC.

15. Not reproducible from the paper alone: how the linear background was subtracted at fields above H_s for in-plane fields.

16. There is no comparison sample with symmetric (orthorhombic) interfaces, for example LCMO capped by a different oxide. Such a sample would test the claim that the CRO interfaces are what matter.

17. The main text relies heavily on 27 supplementary figures for essential controls.

18. Outlook claims. "Programmable Hall functionalities" and "planar-geometry-compatible Hall readout" are presented as vision. They are reasonable as such, but the signal is a few nΩ·cm at 10 K and gating has only been shown to suppress it.
