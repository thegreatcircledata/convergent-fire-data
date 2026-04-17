# Reproducibility Data Package

## Paper Title

**Convergent Evolution of Fire Management Across Three Continents: Statistical Evidence for Independent Cultural Optimization of Fire Regimes**

**Author:** Elliot Allan, [Deep Time Research Institute](https://deeptime-research.org) — elliot@deeptime-research.org — ORCID [0009-0008-8541-0944](https://orcid.org/0009-0008-8541-0944)

> ⚠️ Manuscript status: between submissions. The analysis and data below are stable; the target journal is under review and the README will be updated when a new submission is lodged.

---

## Overview

This package contains all data, analysis code, and results needed to fully reproduce the statistical analyses reported in the paper. The paper tests whether Aboriginal Australian, Native Californian, and West African cultures independently converged on equivalent fire management strategies — specifically the same burning season (early dry), the same fire intensity (low), and the same spatial pattern (mosaic) — at rates significantly exceeding chance. A Fisher combined probability test across five fire management parameters yields a combined p-value of 0.0104 (5-parameter model) or 0.0066 (4-parameter model).

The package is organized as follows:

```
data_package/
  README.md                          — this file
  codebook.md                        — data dictionary for all JSON fields
  data/
    aboriginal_australian.json       — 22 studies, Aboriginal Australian burning practices
    native_californian.json          — 22 studies, Native Californian burning practices
    west_african.json                — 22 studies, West and Southern African burning practices
    additional_cultures.json         — supplementary data from ~25 additional cultures
    suppression_consequences.json    — modern comparison: ecological costs of fire suppression
  analysis/
    convergence_test.py              — main analysis script (reproduces all primary results)
    convergence_results.json         — primary analysis output
    fisher_sensitivity.json          — Fisher combined probability sensitivity analysis
```

---

## Software Requirements

- **Python 3.8 or later**
- **numpy** (any version >=1.20 sufficient; tested with numpy 2.x)
- **scipy** (any version >=1.7 sufficient; tested with scipy 1.14.x)
- Standard library modules: `json`, `pathlib`, `itertools`, `collections`, `warnings`

Install dependencies with:

```bash
pip install numpy scipy
```

No other external packages are required. The script has no dependency on any proprietary or non-standard library.

---

## Reproducing the Analyses

### Step 1: Verify directory layout

Ensure the files are arranged exactly as shown in the tree above. The script locates the data directory relative to its own path (`../data` from `analysis/convergence_test.py`), so the relative positions of the `data/` and `analysis/` directories must be preserved.

### Step 2: Run the convergence analysis

From any working directory, run:

```bash
python /path/to/data_package/analysis/convergence_test.py
```

This will:

1. Load all four culture data files from `data/` (the script reads all `*.json` files in that directory; `suppression_consequences.json` is not in `data/` so is not consumed by the primary analysis).
2. Extract the five fire management parameters (timing, intensity, patch_size_ha, pattern, rotation_years) for each culture.
3. Compute convergence indices for each parameter using the categorical and continuous methods described in the paper.
4. Run permutation-based null models (10,000 iterations, random seed 42) for each parameter.
5. Run the observability prediction test (Spearman rank correlation between convergence index and ecological feedback lag).
6. Write results to `analysis/convergence_results.json`.

Expected console output ends with a summary table of convergence indices and p-values matching those in `convergence_results.json`. Runtime is approximately 5–30 seconds depending on hardware.

### Step 3: Inspect sensitivity results

`fisher_sensitivity.json` was produced by applying Fisher's method to different subsets of the five parameters. It is a static output file documenting the robustness of the combined p-value to inclusion or exclusion of parameters with sparse data (particularly `patch_size_ha`, which covers only two of the three primary cultures). To regenerate this file, extract the `p_values` arrays from `convergence_results.json` for the desired parameter subsets and apply:

```python
from scipy import stats
chi2 = -2 * sum(math.log(p) for p in p_values)
combined_p = 1 - stats.chi2.cdf(chi2, df=2*len(p_values))
```

All three sensitivity variants (3-parameter, 4-parameter, 5-parameter) yield combined p < 0.015. The 4-parameter result (p = 0.0066) is the primary reported value because it excludes `patch_size_ha`, which has data for only 2 of 3 cultures.

### Step 4: Verify against stored outputs

The files `convergence_results.json` and `fisher_sensitivity.json` in `analysis/` are the stored outputs from the analysis run on 2026-03-31. Re-running the script should reproduce all values exactly (the null model uses a fixed random seed of 42).

---

## Data Sources

### aboriginal_australian.json

**Contents:** 22 study records covering Aboriginal Australian fire management practices across multiple ecosystem types (desert spinifex, northern savanna, coastal heath, montane), compiled from peer-reviewed literature.

**Key references:**

- Bird, D.W., Bliege Bird, R., & Parker, C.H. (2005). Aboriginal Burning Regimes and Hunting Strategies in Australia's Western Desert. *Human Ecology*, 33(4), 443–464. https://doi.org/10.1007/s10745-005-5155-0
- Bliege Bird, R., Bird, D.W., Codding, B.F., Parker, C.H., & Jones, J.H. (2008). The 'fire stick farming' hypothesis: Australian Aboriginal foraging strategies, biodiversity, and anthropogenic fire mosaics. *PNAS*, 105(39), 14796–14801. https://doi.org/10.1073/pnas.0804757105
- Russell-Smith, J., Cook, G.D., Cooke, P.M., Edwards, A.C., Lendrum, M., Meyer, C.P., & Whitehead, P.J. (2013). Managing fire regimes in north Australian savannas: applying Aboriginal approaches to contemporary global problems. *Frontiers in Ecology and the Environment*, 11(1), e55–e63.
- Additional studies covering Northern Territory savanna, southeastern heath, Arnhem Land, and Torres Strait regions.

---

### native_californian.json

**Contents:** 22 study records covering Native Californian fire management across California's major vegetation types (grassland, oak woodland, mixed conifer forest, chaparral/shrubland, riparian), compiled from peer-reviewed fire ecology and ethnoecology literature.

**Key references:**

- Stephens, S.L., Martin, R.E., & Clinton, N.E. (2007). Prehistoric fire area and emissions from California's forests, woodlands, shrublands, and grasslands. *Forest Ecology and Management*, 251(3), 205–216.
- Keeley, J.E. (2002). Native American impacts on fire regimes of the California coastal ranges. *Journal of Biogeography*, 29(3), 303–320.
- Swetnam, T.W. (1993). Fire History and Climate Change in Giant Sequoia Groves. *Science*, 262(5135), 885–889.
- Anderson, M.K. (2005). *Tending the Wild: Native American Knowledge and the Management of California's Natural Resources*. University of California Press.
- Lewis, H.T. (1993). Patterns of Indian Burning in California: Ecology and Ethnohistory. In T.C. Blackburn & K. Anderson (Eds.), *Before the Wilderness: Environmental Management by Native Californians*. Ballena Press.

---

### west_african.json

**Contents:** 22 study records covering West African and Southern African traditional fire management practices (primarily from Mali, Senegal, Niger, Ghana, and comparative southern African work from South Africa and Botswana), compiled from peer-reviewed human ecology, remote sensing, and fire ecology literature.

**Key references:**

- Laris, P. (2002). Burning the Seasonal Mosaic: Preventative Burning Strategies in the Wooded Savanna of Southern Mali. *Human Ecology*, 30(2), 155–186. https://doi.org/10.1023/A:1015685529180
- Mbow, C., Nielsen, T.T., & Rasmussen, K. (2000). Savanna fires in east-central Senegal: Distribution patterns, resource management and perceptions. *Human Ecology*, 28(4), 561–583. https://doi.org/10.1023/A:1026487730947
- Laris, P., & Wardell, D.A. (2006). Good, bad or 'necessary' evil? Reinterpreting the colonial burning experiments in the savanna landscapes of West Africa. *The Geographical Journal*, 172(4), 271–290.
- Archibald, S. (2021). On the problems and promises of savanna fire regime change. *Nature Communications*, 12, 4891.
- Nieman, W.A., van Wilgen, B.W., & Leslie, A.J. (2021). A review of fire management practices in savanna-type protected areas in Africa. *Journal of Environmental Management*, 289, 112471.

---

### additional_cultures.json

**Contents:** Supplementary records for approximately 25 additional cultures across five continents (South America: Krahô, Xavante, Brazilian Cerrado IFM programs; South/Southeast Asia: Mizo, Naga and other NE Indian tribal groups, Dayak from Kalimantan; Europe: Scottish/British muirburn tradition, Norwegian coastal heathland, Swedish forestry; Central Asia: Kazakh and Mongolian pastoral; Africa: Maasai, Khwe-San and Mbukushu, Khoekhoe, Mozambique communities; Pacific: Maori, Kanume; North America: Native American Great Plains). These data are used in the supplementary analysis and cross-referenced in `convergence_results.json` under `additional_cultures_summary`.

**Key references (selected):**

- Mistry, J., Berardi, A., Andrade, V., et al. (2005). Indigenous Fire Management in the cerrado of Brazil: The Case of the Krahô of Tocantíns. *Human Ecology*, 33(3), 365–386.
- Welch, J.R., Brondízio, E.S., Hetrick, S.S., & Coimbra, C.E.A. (2013). Indigenous Burning as Conservation Practice: Neotropical Savanna Recovery amid Agribusiness Deforestation in Central Brazil. *PLOS ONE*, 8(12), e81226.
- Schmidt, I.B., Moura, L.C., Ferreira, M.C., et al. (2018/2021). Prescribed Burning Reduces Large, High-Intensity Wildfires and Emissions in the Brazilian Savanna. *Fire*, 4(3), 56.
- Pyne, S.J. (1997). *Vestal Fire: An Environmental History, Told Through Fire, of Europe and Europe's Encounter with the World*. University of Washington Press.

---

### suppression_consequences.json

**Contents:** Quantitative records documenting the ecological and economic consequences of replacing traditional fire management with fire suppression policy, organized by region (Australia, California, West Africa). This file underpins the modern comparison section of the paper. It is not consumed by `convergence_test.py` and is provided for transparency and further research.

**Key references:**

- Russell-Smith, J., et al. (2013). Managing fire regimes in north Australian savannas. *Frontiers in Ecology and the Environment*, 11(1), e55–e63.
- Stephens, S.L., Martin, R.E., & Clinton, N.E. (2007). Prehistoric fire area and emissions. *Forest Ecology and Management*, 251(3), 205–216.
- Mallek, C., Safford, H., Viers, J., & Miller, J. (2013). Modern departures in fire severity. *Ecosphere*, 4(12), 153.
- Kreider, M.R., et al. (2024). Fire suppression makes wildfires more severe. *Nature Communications*, 15, 2412.
- Archibald, S. (2021). On the problems and promises of savanna fire regime change. *Nature Communications*, 12, 4891.
- Singh, J., et al. (2023). Effects of long-term fixed fire regimes on African savanna vegetation. *Journal of Applied Ecology*, 60(4), 699–710.

---

## File Descriptions

| File | Type | Records | Description |
|------|------|---------|-------------|
| `data/aboriginal_australian.json` | Input data | 22 studies | Primary culture dataset 1 |
| `data/native_californian.json` | Input data | 22 studies | Primary culture dataset 2 |
| `data/west_african.json` | Input data | 22 studies | Primary culture dataset 3 |
| `data/additional_cultures.json` | Input data | ~56 studies/records | Supplementary cultures |
| `data/suppression_consequences.json` | Input data | ~25 records | Modern comparison (not used by convergence_test.py) |
| `analysis/convergence_test.py` | Analysis script | — | Main Python analysis (reproduces primary results) |
| `analysis/convergence_results.json` | Output | — | Primary analysis results (CI values, p-values, Fisher combined test, additional cultures summary) |
| `analysis/fisher_sensitivity.json` | Output | — | Sensitivity analysis of Fisher combined p-value across 3-, 4-, and 5-parameter subsets |

---

## License

All data and analysis code in this package are released under the **Creative Commons Attribution 4.0 International License (CC-BY 4.0)**.

You are free to share and adapt this material for any purpose, provided appropriate credit is given to the author, a link to the license is provided, and any changes made are indicated.

Full license text: https://creativecommons.org/licenses/by/4.0/

---

## Citation

If you use this data package, please cite the paper as:

> Allan, E. (2026). *Convergent Evolution of Fire Management Across Three Continents: Statistical Evidence for Independent Cultural Optimization of Fire Regimes.* Deep Time Research Institute. Data package: https://github.com/thegreatcircledata/convergent-fire-data. CC-BY 4.0. Manuscript status: between submissions.

---

## AI disclosure

Claude (Anthropic) was used as a computational research assistant for code generation, statistical analysis, and manuscript drafting. All analyses were conceived, directed, and verified by the author, who takes full responsibility for the content.

---

## Contact

Elliot Allan, Deep Time Research Institute — elliot@deeptime-research.org

The corresponding author is affiliated with the Deep Time Research Institute, a registered 501(c)(3) nonprofit research organisation.
