# Tree growth 2017–2026 at Avonside under effective rain

25 December 2026. Plan: `docs/plan_tree_growth_effective_rain.md` (terrasim-avonside, branch `plan/tree-growth-effective-rain`). Runs go from 1 March 2017 to 24 December 2026, the last day SILO served.

## What was asked

How the effective-precipitation work (canopy store, litter store, dynamic infiltration with water repellency, run-on to trees) changes seasonal soil water and ten years of tree growth, using terrasim-avonside's TOPMODEL step and the DAESimTreeCell tree model.

## Answer in brief

- **Infiltration excess never happens at hourly resolution.** No hourly rain from 2006 to 24 December 2026 exceeded any cell's infiltration cap (the lowest about 13 mm/h even with dry, repellent litter), so the dynamic-infiltration scenario (S2) and the wick scenario (S3) are identical to S1. Infiltration excess and the wick matter only for sub-hourly bursts (see the README's radar storm), which are too few to show in a ten-year growth run.
- **What does change the water is interception.** Under existing tree cover, the canopy store (0.65 mm) and the litter store (2 mm) together take 17–27% of rain at the cell scale where cover is 0.56–0.92. Open Top farm cells lose nothing.
- **Seasonal soil water (TOPMODEL, 113 ha, 2007–2026):** filtered rain lowers the root-zone store in every month (share of capacity in January 0.28–0.29 → 0.23–0.24, in July 0.61–0.64 → 0.52–0.54 across the parts), lowers the median water table by about 0.1 m (1.8–2.3 m → 1.9–2.4 m, all below the 1 m tree reach), and cuts recharge by 24 mm/yr and baseflow by 22 mm/yr. 2026 was dry (442 mm to 24 December): the S1 root-zone store averaged 0.30 of capacity, against 0.36 over 2007–2025.
- **Tree growth (DAESimTreeCell):** by 24 December 2026, planted trees are 0.33–1.27 m shorter under filtered rain in the three forested parts, and as tall as before in open Top farm cells. The loss is largest in the Northerly woodland (0.77–1.27 m), where existing cover is densest, and it appears from about 2022, once the trees are big enough to be water-limited. In dry 2026, forested-part trees grew 0.10–0.20 m under filtered rain against 0.22–0.27 m under rain as now.

![Height and stem diameter](tree_growth_effective_rain.png)

Height (top) and stem diameter (bottom) of a tubestock tree planted 1 March 2017, one panel per farm part. Dashed: S0, rain as now with the model's own interception. Blue: S1–S3, filtered rain, median cell, with the band spanning the p10 and p90 infiltration cells. Each S0 line serves all three cells of its part, which have identical weather.

![Seasonal soil water](soil_water_season.png)

(a) TOPMODEL root-zone store by month, mean of the four parts with their range; (b) median water-table depth by part; (c) water balance of the 113 ha domain, 2007–2026.

## By cell

| part | cell | tree cover | water into soil S0 → S1 (mm/yr) | transpiration S0 → S1 (mm/yr) | height 24 Dec 2026 S0 → S1 (m) | stem diameter S0 → S1 (cm) | height gain in 2026 S0 → S1 (m) |
|---|---|---|---|---|---|---|---|
| Top farm | p10 | 0.67 | 508 → 408 | 98 → 69 | 7.81 → 6.96 | 8.8 → 7.9 | 0.38 → 0.23 |
| Top farm | median | 0.00 | 508 → 508 | 98 → 98 | 7.81 → 7.81 | 8.8 → 8.8 | 0.38 → 0.38 |
| Top farm | p90 | 0.00 | 508 → 508 | 98 → 98 | 7.81 → 7.81 | 8.8 → 8.8 | 0.38 → 0.38 |
| Upper forest | p10 | 0.62 | 508 → 414 | 137 → 100 | 8.77 → 7.98 | 10.5 → 9.4 | 0.27 → 0.14 |
| Upper forest | median | 0.83 | 508 → 383 | 137 → 91 | 8.77 → 7.71 | 10.4 → 9.1 | 0.26 → 0.12 |
| Upper forest | p90 | 0.25 | 508 → 471 | 137 → 121 | 8.76 → 8.43 | 10.4 → 10.0 | 0.27 → 0.20 |
| Northerly woodland | p10 | 0.92 | 508 → 371 | 157 → 101 | 9.10 → 7.83 | 11.3 → 9.7 | 0.24 → 0.10 |
| Northerly woodland | median | 0.89 | 508 → 375 | 157 → 103 | 9.10 → 7.90 | 11.3 → 9.7 | 0.24 → 0.10 |
| Northerly woodland | p90 | 0.58 | 508 → 421 | 157 → 120 | 9.10 → 8.33 | 11.3 → 10.3 | 0.24 → 0.12 |
| Lower forest flats | p10 | 0.56 | 508 → 424 | 170 → 131 | 9.14 → 8.40 | 11.9 → 10.9 | 0.22 → 0.12 |
| Lower forest flats | median | 0.62 | 508 → 414 | 170 → 127 | 9.14 → 8.29 | 11.9 → 10.8 | 0.22 → 0.11 |
| Lower forest flats | p90 | 0.33 | 508 → 458 | 170 → 146 | 9.14 → 8.73 | 11.9 → 11.3 | 0.22 → 0.16 |

Full table with water stress, GPP and checks: `tree_growth_summary.csv`.

## Method

1. **Forcing.** SILO Data Drill daily weather at the farm point, 2006–2025 (`silo_avonside_20y_daily.npz`) and 1 January to 24 December 2026 (fetched 25 December 2026). Daily rain split into hours with the BARRA-C2 hourly shape of the farm cell, keeping SILO's daily totals; wet days with a dry BARRA day, and all of 2026 (no BARRA), borrowed the shape of the same month's day with the nearest total. Temperature lapsed 6.5 °C/km from SILO's 861 m to each part's mean elevation (1175, 1055, 995, 951 m).
2. **Cells.** In each part, the cells at the 10th, 50th and 90th percentile of the soil mosaic's infiltration capacity (`avonside_soil_mosaic.npz`, v2), with their texture-based capacity, lidar tree fraction and SLGA 0–30 cm sand (`cells.csv`).
3. **Surface filter, hourly** (`filterlib.py`). Each cell is a tree patch (its tree fraction) and a grass patch. Tree patch: canopy store 0.65 mm per unit canopy area (Bulcock & Jewitt 2012, high case), then `pysoilwater.LitterLayer` (5 t/ha × 0.4 mm per t/ha), whose repellency valve (severity 0.8 × sand) sets the infiltration cap. Grass patch: no store, a topsoil repellency valve (severity 0.15 × sand). No macropore gain (Eldridge & Freudenberger 2005 found none on coarse soils). S2 caps infiltration and loses the excess; S3 also sends grass-patch excess to the tree patch.
4. **Fitted drying rates.** With wet-canopy drying at 2 × tall-crop ET, canopy interception was 17.9% at 55% cover, against the README's 10.4%. The README's 8.0–10.4% equals its own closed-canopy 14.5–18.9% times the cover, which suggests it may scale cover twice; its code is not in the repo, so this could not be checked. Drying was set to 0.457 × tall-crop ET so the canopy reproduces 10.4%, and litter drying to 0.064 × short-crop ET so litter takes 8.9% of rain under full cover (measured: 8.5%). Both are fits, not measurements.
5. **Tree model** (`treejobs2026.py`). DAESimTreeCell aa3a6be on DAESIM 4d889a6, default parameters, tubestock planted 1 March 2017 at 400 stems/ha, run to 24 December 2026. S0: SILO rain with the model's own interception (0.2 mm per unit LAI). S1: filtered water, with the model's interception kept only on the open share of the cell, so the existing canopy is not counted twice (`tree_interception_switch.patch`, applied to a copy; the repo is unchanged).
6. **TOPMODEL.** `step_topmodel.py` on the 113 ha model domain at 3 m, default parameters, root-zone capacity from the mosaic's plant-available store, FAO56 short-crop ET, 2006 to 24 December 2026 with 2006 as spin-up. S1 rain per cell is rain minus tree fraction × the daily interception of a fully treed patch.

## Checks

- Daily carbon and water balances close in every tree run (largest error 3e-13).
- The filter and TOPMODEL reproduce the earlier runs to 2025 exactly; 2026 only extends them.
- Canopy-only water reaching the soil at 55% cover: 481 mm/yr (README 481–494), by the fit above.
- S0 heights on 24 December 2026 are 7.8–9.1 m, below v1's 8.4–10 m for the same dates. This run lapses temperature to each part's elevation and uses SILO's own 2026 data, where v1 scaled NASA POWER.

## What this does not show

- Nothing is fitted to measured growth; the comparison is between scenarios.
- Infiltration excess needs sub-hourly rain (radar at 6 min) to appear; hourly forcing cannot produce it.
- The repellency severities, litter mass and both drying rates are guesses or fits; macropore gain is off.
- Trees do not reach the TOPMODEL water table in this setup (median 1.8–2.4 m, reach 1 m), and TOPMODEL is not coupled to the tree runs.
- No tree deaths, grazing or grass competition.
