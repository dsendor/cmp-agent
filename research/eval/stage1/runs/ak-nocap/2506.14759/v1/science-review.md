A. Must address

1. The central "fully tunable / on-off switch" claim rests on an idealized, noise-free device model, and its robustness is never tested. The zero of β₁ (and so the switch) comes from the asymmetric confinement: the Ge/GeSn interface on one side and the surface barrier on the other (p. 2, p. 3, Fig. 1b). The surface barrier is only "assumed to be a thin, large band offset material", which "could be a very thin Si capping (a few ångströms), an oxide, or a combination thereof" (p. 2). Its height, thickness and interface quality are not specified in the main text. The main text includes no interface roughness, Sn alloy disorder, strain inhomogeneity or relaxation, or charge noise. It does not check how F_z* moves with Sn content x, well thickness l_z or barrier parameters. The required fields are large: F_z* ≈ 4.4 V/µm, and the plots go up to 15 V/µm. The paper does not discuss whether such fields can be reached in MOS-type gate stacks without breakdown or charge trapping. The claims of a usable "on/off SOI switch" (abstract), an "idle mode" (Conclusion) and "robust spin qubit applications" (abstract) depend on β₁ = 0 being reachable and stable in a real device. It shows that the zero exists and is insensitive to l_x, l_y and θ within the model (Fig. 3b–c). It does not show robustness to the perturbations that would set the operating window in practice. (Whether the Supplemental Material addresses part of this, I cannot tell from the PDF provided.)

C. Minor

2. Rabi frequencies only in normalized units. Fig. 3 gives Ω in units of ω_B F_ac/F_z (×10³), and the paper makes no quantitative comparison with Ge/SiGe heavy-hole (HH) EDSR rates or β values. So "inherently large" and "strong" RSOI (title, abstract) are supported only qualitatively against HH systems. Fig. 2b gives β₁ᵖ of a few meV·nm, but the paper does not set these values against published HH numbers.

3. Reproducibility depends on the Supplemental Material and the authors' earlier work. The following are deferred to the Supplemental Material [60] and to Refs. [56, 57]: the k·p parametrization of Ge₁₋ₓSnₓ (band offsets, Luttinger parameters vs x, elastic constants), the surface-barrier model, the perturbative framework and the large-l_x consistency check. No code or numerical details (basis size, discretization) are given.

4. Novelty relative to Refs. [56, 57] is not stated. Those earlier papers by the same first and last authors already report LH ground states and large linear-in-k RSOI in Ge/GeSn. What is new here (the zero/switch, and the channel and dot geometries) should be stated explicitly.

5. Breakdown of the perturbative treatment. The perturbative treatment breaks down for l_z ≲ 10 nm, where g⊥ᵖ diverges (p. 3). This is acknowledged, but Fig. 2a–b still plot down to 10 nm without marking where the results are reliable.

6. Materials feasibility not discussed. The paper does not address critical thickness or relaxation of a 15 nm tensile Ge layer on relaxed Ge₀.₈₄Sn₀.₁₆, or the thermal stability of high-Sn GeSn. Ref. [55] is cited only for LH ground states.

7. Figure parameters are inconsistent across panels. Fig. 1b uses x = 10% and Fig. 1c uses x = 16%. The Fig. 3 caption mentions φ = π/2, but φ is not defined anywhere in the text.

8. Small textual errors. "wether" (p. 3), "valance band" (p. 2) and "Notwithstanding the tunability" (p. 1). The phrase "leakage states if g⊥ ≈ 0" in the Conclusion is unclear without Ref. [63].

9. The "spinless spin qubits" link [63] is a one-sentence suggestion. The paper does not analyse how a vanishing g⊥ interacts with the qubit definition at B₀ = 0.05 T.

10. There is no quantitative benchmark against another method, against a higher-level calculation (e.g., full numerical diagonalization vs the perturbative effective model), or against experiment. The only check the paper mentions is the large-l_x consistency check in the Supplemental Material (Fig. 2e, the l_x → ∞ limit).

11. "The large in-plane g-factor also facilitates the integration of superconductors". This is asserted, not analysed.
