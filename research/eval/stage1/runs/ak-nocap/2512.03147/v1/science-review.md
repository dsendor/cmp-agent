A. Must address

1. The DFT does not reproduce the measured SdH frequencies, and the agreement shown comes from an ad hoc Fermi-level shift. This undercuts the conclusion that "the quantum oscillations response is governed by the stacking sequence" (end of "Electronic properties"; Conclusions). At the calculated charge transfer, AB|AB (S2-like) gives 131 and 444 T, against a measured 170 T. ABAB|ABAB gives 70 and 296 T, and ABCA|ABCA gives 28, 311 and 330 T, against a measured 91 and 176 T for S4. A shift of ≈0.1 eV is then applied, to S4 only. It gives 27/183 T (ABAB) and 126/214 T (ABCA). Neither set matches 91/176 T cleanly. The 27 T pocket is not observed. No shifted result is reported for S2. The shift is justified by "plausible variations in interlayer spacing" and stacking faults, but neither is calculated or measured. The measured β frequency is nearly the same in S2 and S4 (170 vs 176 T), while the calculations predict clearly different pocket sets for the two stages. The paper does not discuss this. Other explanations are not ruled out: a common minority phase, mixed staging (which the Synthesis section says occurs with longer growth), or the residual graphite seen in XRD (Fig. S1). Measurements that would tie each frequency to a pocket are missing: angle dependence (2D vs 3D Fermi surface), effective masses from temperature dependence, Dingle analysis, and Hall carrier type and density. As it stands, the transport and DFT are qualitatively consistent: hole doping of the graphene gives larger pockets than in graphite. They do not discriminate between stackings.

2. The electronic-structure model probably misrepresents α-RuCl₃, which controls the charge transfer the whole interpretation depends on. The calculations are non-spin-polarized GGA with no Hubbard U and no spin–orbit coupling (Methods, "Computational details"). The RuCl₃ layer is also tensile-strained by ≈4% (main text), or ≈1% according to the SI. The two numbers are inconsistent. In this approach RuCl₃ is metallic. Fig. S5c shows RuCl₃ bands crossing E_F. Yet the main text describes RuCl₃ as "remaining rather insulating", citing Ref. 38 rather than its own calculation. Earlier work by the same group on graphene/α-RuCl₃ (Ref. 12) used methods that treat RuCl₃ as a correlated, magnetic insulator. The size of the Fermi-level shift (0.68 eV and 0.48 eV, "Electronic properties") and the resulting pocket areas could depend on this choice. The strained-versus-unstrained benchmark (Fig. S4a) tests only the strain approximation, not the functional. Taken together, the quantitative DFT–SdH comparison in issue 1 is weaker than presented.

3. The structure determination is underconstrained, and the text claims more than it delivers. The stacking sequences in Table I are inferred from c-axis periodicity together with assumptions 1–4, by analogy with other chloride intercalation compounds. Only (hk0) and (00l) reflections are accessible (Fig. S1 caption), so interlayer registry (A/B/C) cannot be measured. Even so, the Conclusions say "we determined the crystal structure". Assumption 1 says RuCl₃ is incommensurate with the graphite host, yet the reflections are indexed on a single a = 29.6 Å hexagonal cell. The paper does not explain how these fit together, or which N×M / n×m supercell the 29.6 Å corresponds to. No compositional analysis (EDS, TGA or mass uptake) is reported to confirm stoichiometry or rule out Ag or excess-Cl incorporation, even though AgCl is in the ampoule. S2 and S4 are not shown to be phase-pure: residual graphite is present, and "mixed stage intercalation and/or disordered compounds" are mentioned. This feeds directly into issue 1.

4. The title and abstract claim more than the results show. The title calls the material "a new three-dimensional platform for exotic quantum phases". The abstract says the results "demonstrate" a "robust route" to "novel correlated and topological states", and the introduction says the samples are "fully characterize[d]". No exotic, correlated, magnetic or topological phase is measured or calculated. There is no magnetization, specific heat or low-temperature anomaly, and the calculations are non-magnetic. The "flat-band" connection (Fig. 4, "formation of a flat band") is a feature of the pristine multilayer bands that the paper cites, not a demonstrated property of the intercalate. "Robust" is not backed by any statement about how many growths were made or how reproducible staging is. A title and abstract built around "synthesis, structure and quantum oscillations of α-RuCl₃-intercalated graphite" would match the evidence.

C. Minor

5. Fig. 2 units. Panel b gives Kish graphite ρ in μΩ cm (a few μΩ cm at low T), while panel c gives 2–15 mΩ cm at 2.5 K. Either the units or the samples differ. The S4 resistivity is not shown in panel b.

6. Harmonic assignments are loose. "2ν₁ = 9.3 T" against 2 × 4.13 = 8.26 T; 2β = 359 T against 340 T; 2β = 347 T against 352 T. FFT window, frequency resolution (only a 4–9 T field window) and uncertainties on the SdH frequencies are not stated.

7. Inconsistent notation. d_Gr–Gr is 3.54 Å in the Methods but 10.241 Å in the SI, where it means a different distance. The Fig. S3 caption uses "S1/S2" for supercells, which clashes with the S2/S4 stage labels. The strain is ≈4% in the main text and ≈1% in the SI.

8. Typos. "α-CuI₃" in the Table I caption; "heretostructures"; "University of of Tennessee"; "hdva" vs "dhva"; "RRE"/"RRR" formatting.

9. Fermi-surface areas are extracted by hand. Pocket boundaries are drawn by connecting "the highest intensity points" of smeared unfolded spectral weight (Methods). The systematic error is acknowledged but not quantified. The dhva code is applied only to A|A.

10. No information on sample statistics. The number of samples measured and whether the SdH frequencies repeat across crystals are not stated.

11. Thin control experiment. The Cl₂-annealing control (Fig. 2b) is useful but has no SdH data.

12. The Bader charge trend (Fig. S4b) has no context. Its magnitudes (≈0.09–0.105 e per formula unit) are not compared with the ≈0.05 e per Ru reported in earlier heterostructure work, beyond a qualitative "consistent with".

13. Synthesis. Missing: yield, number of attempts, and how reliably 22 h and 48 h give single-stage material.

14. XRD. Refinement statistics and the supercell model are not given.

15. Transport. Sample geometries are acknowledged to be uncertain. The polynomial background order and FFT window are not specified.

16. DFT. Structures and input files are not released. Data and code: Data are "available upon reasonable request". No code or structure files are deposited.

17. The structure section mixes assumptions with results.

18. The motivation sections lean on rhombohedral-graphene superconductivity and Kitaev physics that the work does not touch.
