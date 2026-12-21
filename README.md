# HLTH-20161: Pure Lean 4 Formal Resolution of HLTH-20161: Grand Challenges in Nutrition, Micronutrient Fortification, and Sustainable Diet Affordability

[![Verify Lean 4](https://github.com/sntntHb/hlth-20161-grand-challenges-nutrition-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20161-grand-challenges-nutrition-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20161** (Johannes le Coutre, *"Grand Challenges in Nutrition"*, *Frontiers in Nutrition*, 2014, `doi:10.3389/fnut.2014.00001`).

## Verification
```bash
lean -o GrandChallengesNutritionResolution.olean GrandChallengesNutritionResolution.lean
python3 verify_all.py
```
