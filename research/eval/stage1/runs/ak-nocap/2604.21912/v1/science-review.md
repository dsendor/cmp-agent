A. Must address

1. All the device-quality evidence comes from one device, but the claims are framed as general. The capacitance, nSOT magnetometry, TMF, ℓ_mfp extraction, current imaging and the channel-versus-square comparison all come from a single 13-layer device. The 0.5 µm channel appears to be part of the same patterned flake (Fig. 2a inset; Fig. S6 insets). The abstract says the method "enable[s] highly uniform devices exceeding 1300 µm²" and gives a "disorder mean free path exceeding 200 µm". The 1300 µm² figure comes from a different device (Fig. S5d–f). For that device and the other four in Fig. S5, only optical and IR images are shown. No transport, capacitance or magnetometry data are given for them. The fabrication statistics (Fig. 1g,h; Fig. S4b) show that large rhombohedral *areas* can be made and transferred reproducibly. They say nothing about whether *electronic quality* (ℓ_mfp, uniformity) is reproducible from device to device. The conclusion that standard metrics of "area, yield, and uniformity" enter "a qualitatively new regime" therefore mixes two kinds of evidence: area and yield are statistical, uniformity and mobility are a single example. This does not undermine the exfoliation result. It does limit how far the "ultrahigh mobility" and "highly uniform devices" framing can be generalised.

2. The quantitative ℓ_mfp > 200 µm is a model-dependent lower bound, not a measurement. In Methods (Eqs. 2–6), ℓ_mfp(T) is obtained as −πd/2 / ln[A(T)/A₀], where A₀ is the low-temperature peak area. This normalisation assumes the lowest-temperature data are in the ℓ → ∞ limit. As a result, ℓ_mfp at the lowest temperatures is unbounded by construction. The authors acknowledge this: the analysis "is not well suited to determine the mean-free path at lowest temperatures" and "we can only note that ℓ₀ ≥ 200 µm below 30 K". Because d ≈ 5 µm, a value of 200 µm corresponds to only a few-percent decrement in peak area relative to A₀. The analysis also attributes all temperature-dependent suppression of A_peak to bulk scattering. Boundary diffusivity (p = 0.5 in the simulations) and any temperature dependence of the contacts are not separated out. The qualitative ballistic picture is well supported: there are up to five boundary reflections on every edge (Fig. 3c), and the bend resistance is negative up to about 150 K (Fig. S6c). These support ℓ_mfp of tens of µm. The specific ">200 µm" in the abstract, and the comparison to best-in-class graphene [44–46], are less firmly supported than the text implies. The value should be presented explicitly as a lower bound tied to the normalisation, and its sensitivity to the choice of A₀ should be given.

C. Minor

3. Core recipe underspecified. The tape ("polymer based tape") is not identified. The graphite source (natural or synthetic, supplier, how many crystals) is not stated. Ramp and immersion times are not given. These are the key parameters for a method based on differential thermal contraction.

4. Exfoliation statistics (Fig. 1g; Methods). The numbers of flakes, chips, crystals and sessions per method are not stated in the text; roughly 100 versus 40 points can be estimated from the plot. Domain outlines are drawn by hand (Fig. S2), and there is no blinding. The claim that the shock "induces a partial conversion of Bernal to rhombohedral stacking, likely via ... stress" is speculative. No control experiment (for example, heating without quench, or quench without heating) separates conversion from selection or cleaving effects.

5. Yield breakdown (Fig. S4b). The per-technique comparisons are not controlled: several factors vary at once, the data come from seven people, and the counts are small (e.g. 11/12 vs 18/22 vs 20/28). "Yield" means no relaxation after transfer, not a working device. The abstract's "fabrication yields of ~90%" should say this.

6. Effective-mass agreement is overstated. The fit gives m* = 0.075 ± 0.05 mₑ, an uncertainty of about 67%. Calling this "excellent agreement" with 0.078 mₑ overstates how discriminating the test is.

7. Fig. 3 panel labels are inconsistent. The caption assigns (i) to ℓ_mfp and (j) to V_peak/A_peak, but the panels show the reverse. The text cites "Fig. 3i" for ℓ_mfp and "Fig. 3j" for m*. The caption also contains the typo "First TMF peak for at T=2.0K".

8. Sign and notation in Methods. "W(E,T) ~ exp(πd/(2ℓ_mfp))" should carry a minus sign to be consistent with Eq. 5. Eq. 5 uses V_area while the surrounding text uses A(T) and A_peak.

9. Hydrodynamic modelling relies on chosen or borrowed inputs: ℓ_ee = 50 nm, taken from bilayer graphene [25]; p = 0.5, chosen empirically; an isotropic Fermi surface; ℓ_ee⁻¹ used as a proxy for temperature. The channel and the square are also measured in different contact configurations (local versus bend-type), and the square's response is dominated by ballistic bend effects (Fig. S9a). The "Poiseuille to porous" assignment is therefore a plausible, model-consistent interpretation rather than a uniquely established one.

10. Uncited literature claim. "Exceeding maximum sizes of rhombohedral devices in the literature by at least a factor of two" (p. 4) gives no reference for the prior maximum.

11. Simulation code has no link or archive identifier. The code is cited only as "jackhfarrell/FermiHarmonics: v0.1.0" [61], with no URL or DOI, and there is no data-availability statement. The supplementary video is mentioned but is not part of the PDF.

12. Reference formatting. Several references contain artefacts (e.g. "iSBN: 4158602025" in [1] and [37]; "version Number: 4" in [22]).

13. Key caveats (the ℓ_mfp lower bound, borrowed ℓ_ee) appear only in Methods rather than next to the headline numbers.

14. Forward-looking: the closing claims (RMG becomes "scalable", "a reproducible platform") are aspirational and go beyond a single characterised device.
