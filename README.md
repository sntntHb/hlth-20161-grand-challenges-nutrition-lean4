# HLTH-20161: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20161: Grand Challenges in Nutrition, Micronutrient Fortification, and Sustainable Diet Affordability

[![Verify Lean 4](https://github.com/sntntHb/hlth-20161-grand-challenges-nutrition-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20161-grand-challenges-nutrition-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25498138.svg)](https://doi.org/10.5281/zenodo.25498138)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20161** (Johannes le Coutre, *"Grand Challenges in Nutrition"*, *Frontiers in Nutrition*, 2014, `doi:10.3389/fnut.2014.00001`).

## Verification
```bash
lean -o GrandChallengesNutritionResolution.olean GrandChallengesNutritionResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25498138`](https://doi.org/10.5281/zenodo.25498138)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25498137`](https://doi.org/10.5281/zenodo.25498137)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
