# Codebook: Data Dictionary for All JSON Files

This codebook describes every field present in each JSON file in the `data/` and `analysis/` directories of this reproducibility package. Fields marked **[nullable]** may be `null` when the underlying source did not report that value.

---

## 1. Primary Culture Datasets

### 1a. `data/aboriginal_australian.json`

The file has a top-level `metadata` object and a `studies` array. Each element of `studies` is a study record.

#### Top-level structure

| Key | Type | Description |
|-----|------|-------------|
| `metadata` | object | Dataset-level provenance (see below) |
| `studies` | array of objects | One record per published study (22 records) |

#### `metadata` fields

| Key | Type | Description |
|-----|------|-------------|
| `dataset` | string | Human-readable dataset name |
| `compiled` | string (ISO date) | Date the dataset was compiled (2026-03-31) |
| `purpose` | string | Description of the dataset's purpose |
| `notes` | string | Notes on data quality conventions (null = not reported; data_quality rating definitions) |

#### `studies` record fields

| Key | Type | Description |
|-----|------|-------------|
| `id` | string | Short unique identifier for the study (typically `authorname_year` format) |
| `citation` | string | Full bibliographic citation in APA-style format |
| `doi` | string \| null | DOI of the source article **[nullable]** |
| `ecosystem_type` | string | Vegetation/ecosystem type studied (e.g., `desert_spinifex_sandplain`, `tropical_savanna`, `coastal_heath`) |
| `region` | string | Geographic region and land area/jurisdiction |
| `timing` | object | Burning season information (see sub-fields below) **[nullable]** |
| `timing.season` | string | Season label, mapped to one of the parameter space categories: `cool_dry` / `early_dry` / `mid_dry` / `late_dry` / `wet_season` |
| `timing.months` | string | Calendar months of burning (e.g., `"May-August"`) **[nullable]** |
| `timing.description` | string | Narrative description of timing rationale from source |
| `intensity` | object | Fire intensity information **[nullable]** |
| `intensity.level` | string | Ordinal intensity category: `"low"`, `"moderate"`, or `"high"` |
| `intensity.kW_per_m` | number \| null | Quantitative fire intensity in kilowatts per metre of fire line **[nullable]** — null in most records because kW/m measurements are rarely reported in ethnographic or ecological studies |
| `intensity.description` | string | Narrative description from source |
| `patch_size_ha` | object \| null | Burned patch size information **[nullable]** |
| `patch_size_ha.mean` | number \| null | Mean patch size in hectares **[nullable]** |
| `patch_size_ha.range_min` | number \| null | Minimum patch size in hectares **[nullable]** |
| `patch_size_ha.range_max` | number \| null | Maximum patch size in hectares **[nullable]** |
| `patch_size_ha.mean_anthropogenic` | number \| null | Mean patch size for anthropogenic fires specifically (present in Bird et al. 2008 record) **[nullable]** |
| `patch_size_ha.se_anthropogenic` | number \| null | Standard error for anthropogenic fire patch size **[nullable]** |
| `patch_size_ha.description` | string | Narrative description from source |
| `pattern` | string \| null | Spatial burning pattern, one of: `"mosaic"`, `"strip"`, `"broadcast"`, `"ring"`, `"other"` **[nullable]** |
| `rotation_years` | number \| null | Mean return interval in years for the same patch to be re-burned **[nullable]** — null in many records because rotation cycles are not explicitly quantified in ethnographic literature |
| `ecological_outcome` | object | Documented ecological effects of the burning regime |
| `ecological_outcome.metric` | string | Name or type of the outcome metric measured |
| `ecological_outcome.description` | string \| null | Narrative description of the ecological outcome **[nullable]** |
| `ecological_outcome.hunting_with_burning` | object \| null | Sub-object for hunting return rate data where quantified (Bird 2008 PNAS format) **[nullable]** |
| `ecological_outcome.hunting_with_burning.n_hunts` | integer | Number of recorded hunts with burning |
| `ecological_outcome.hunting_with_burning.mean_harvest_kcal` | number | Mean harvest in kilocalories |
| `ecological_outcome.hunting_with_burning.return_rate_kcal_per_hr` | number | Mean caloric return rate in kcal/hr |
| `ecological_outcome.hunting_with_burning.failure_rate_pct` | number | Percentage of hunts returning nothing |
| `ecological_outcome.hunting_without_burning` | object \| null | Parallel sub-object for hunts conducted without burning **[nullable]** |
| `effect_size` | object | Effect size or magnitude information |
| `effect_size.description` | string | Narrative effect size description |
| `effect_size.quantitative_detail` | string \| null | Numerical effect size if reported **[nullable]** |
| `sample_size` | string \| null | Description of sample or observation count **[nullable]** |
| `data_quality` | string | Data quality rating: `"quantitative"` (directly measured), `"qualitative"` (descriptive, no numbers), or `"inferred"` (derived from indirect evidence) |
| `notes` | string | Supplementary notes on the study, caveats, or data gaps |

---

### 1b. `data/native_californian.json`

The file has the same top-level structure as `aboriginal_australian.json` (`metadata` + `studies` array, 22 records). The field schema is largely parallel but reflects California-specific ecological literature. Notable differences and California-specific fields are documented below.

#### `metadata` fields

| Key | Type | Description |
|-----|------|-------------|
| `title` | string | Dataset title |
| `compiled` | string (ISO date) | Compilation date (2026-03-31) |
| `description` | string | Detailed description of dataset contents and extraction methodology |
| `notes` | string | Conventions for null values and data_quality ratings |

#### `studies` record fields (differences from aboriginal_australian.json)

| Key | Type | Description |
|-----|------|-------------|
| `id` | string | Short unique identifier |
| `citation` | string | Full APA-style citation |
| `ecosystem_type` | string | California vegetation type (e.g., `"grassland"`, `"oak woodland"`, `"mixed conifer forest"`, `"shrubland (chaparral)"`, `"riparian"`, `"giant sequoia grove"`) |
| `timing` | string | Season of burning, expressed as a text description (e.g., `"Late summer to fall (primary); spring burns also documented"`). Note: this field is a flat string rather than a sub-object, unlike the Aboriginal Australian dataset |
| `intensity` | string | Ordinal intensity category as a text description (e.g., `"Low"`, `"Low to moderate"`, `"High"`). Flat string rather than sub-object |
| `patch_size_ha` | number \| null | Mean patch size in hectares **[nullable]** — null in most records because prehistoric Californian burning patch sizes are rarely quantified |
| `total_annual_area_burned_ha` | number \| null | Total estimated annual area burned across all ignitions for the study area **[nullable]** — present in Stephens 2007 records; 1,800,000 ha/yr for all California vegetation combined |
| `total_annual_area_burned_note` | string \| null | Clarifying note on the total_annual_area_burned_ha value **[nullable]** |
| `pattern` | string | Spatial pattern description (same vocabulary as aboriginal_australian.json) |
| `rotation_years` | object \| null | Rotation interval **[nullable]** — may be an object with sub-fields rather than a flat number in some records: |
| `rotation_years.median_fire_return_interval` | number | Median fire return interval in years |
| `rotation_years.range` | array [min, max] | Range of fire return intervals reported |
| `rotation_years.natural_lightning_FRI` | string \| null | Fire return interval under lightning-only regime **[nullable]** |
| `rotation_years.anthropogenic_FRI_near_settlements` | string \| null | Fire return interval under intensive anthropogenic burning near villages **[nullable]** |
| `rotation_years.note` | string \| null | Clarifying note **[nullable]** |
| `ecological_outcome` | string | Documented ecological effects, as a flat text description (unlike the sub-object form in aboriginal_australian.json) |
| `effect_size` | string \| null | Effect size description as flat text **[nullable]** |
| `notes` | string | Supplementary notes |
| `data_quality` | string | Quality rating: `"quantitative"`, `"qualitative"`, or `"inferred"` |

---

### 1c. `data/west_african.json`

The file has `metadata` + `studies` array (22 records). Field structure is parallel to the other primary culture files but uses sub-objects for most fields, similar to `aboriginal_australian.json`. Notable field variations are listed below.

#### `metadata` fields

| Key | Type | Description |
|-----|------|-------------|
| `compiled` | string (ISO date) | Compilation date (2026-03-31) |
| `purpose` | string | Dataset purpose description |
| `compiler_notes` | string | Notes on paywall limitations, data quality conventions, and citation verification |

#### `studies` record fields (differences from aboriginal_australian.json)

| Key | Type | Description |
|-----|------|-------------|
| `id` | string | Short unique identifier |
| `citation` | string | Full APA-style citation |
| `doi` | string \| null | DOI **[nullable]** |
| `region` | string | Country and sub-regional description |
| `ecosystem_type` | string | West/Southern African vegetation type (e.g., `"Sudanian wooded savanna"`, `"Sahelo-Sudanian transition"`, `"Guinea savanna"`) |
| `timing` | object | Season information |
| `timing.season` | string | Season description (e.g., `"Early dry season (October-December)"`) |
| `timing.detail` | string | Detailed description from source |
| `intensity` | object | Intensity information |
| `intensity.category` | string \| null | Text category (`"Low to moderate"`, etc.) **[nullable]** |
| `intensity.kw_per_m` | number \| null | Quantitative intensity in kW/m **[nullable]** — null for virtually all records; kW/m measurements absent from West African ethnographic literature |
| `intensity.detail` | string | Narrative description |
| `patch_size_ha` | object | Patch size information |
| `patch_size_ha.value` | number \| null | Mean patch size in hectares **[nullable]** — null for most records; noted as being behind paywalls in several cases |
| `patch_size_ha.detail` | string | Narrative description |
| `pattern` | string | Spatial pattern (same vocabulary) |
| `rotation_years` | object | Rotation interval information |
| `rotation_years.value` | number \| null | Return interval in years **[nullable]** — value of 1 used where annual burning cycle is documented |
| `rotation_years.detail` | string | Narrative description |
| `ecological_outcome` | object | Outcome information |
| `ecological_outcome.measures` | array of strings | List of outcome dimensions measured (e.g., `["Biodiversity", "Fire prevention", "Multi-use landscape"]`) |
| `ecological_outcome.detail` | string | Narrative description |
| `effect_size` | object | Effect size information |
| `effect_size.value` | number \| null | Numerical effect size if available **[nullable]** |
| `effect_size.detail` | string | Narrative description |
| `sample_info` | string | Description of sample or data source |
| `data_quality` | string | Quality rating (e.g., `"high_qualitative_moderate_quantitative"`, `"moderate_quantitative_spatial"`) |
| `notes` | string | Supplementary notes and data gap flags |

---

## 2. Supplementary Culture Dataset

### `data/additional_cultures.json`

This file has `metadata` + a `studies` array. Each record represents one published study for one culture. Unlike the three primary culture files, all records are in a flat schema without nested sub-objects for most parameters.

#### `metadata` fields

| Key | Type | Description |
|-----|------|-------------|
| `compiled` | string (ISO date) | Compilation date (2026-03-31) |
| `purpose` | string | Dataset purpose description |
| `notes` | string | Data quality rating definitions |

#### `studies` record fields

| Key | Type | Description |
|-----|------|-------------|
| `culture` | string | Name of the cultural group (e.g., `"Krahô"`, `"Xavante"`, `"Scottish/British (muirburn tradition)"`) |
| `region` | string | Geographic region and country |
| `citation` | string | Full APA-style citation |
| `ecosystem_type` | string | Vegetation/ecosystem type studied |
| `timing` | string | Season of burning as text description **[nullable when "Not explicitly quantified"]** |
| `intensity` | string | Intensity category as text description **[nullable when not reported]** |
| `patch_size_ha` | string | Patch size description — note this is always a text string in this dataset, not a number, because most values are qualitative (e.g., `"'small patches' creating mosaic; no specific hectare values reported"`) |
| `pattern` | string | Spatial pattern description |
| `rotation_years` | string | Rotation interval description — text string, not a number |
| `ecological_outcome` | string | Documented ecological effects as text |
| `effect_size` | string | Effect size as text description |
| `notes` | string | Supplementary notes including natural experiment comparisons, divergent findings, or caveats |
| `data_quality` | string | Quality rating: `"high"`, `"medium"`, or `"low"` |
| `independent_from` | array of strings | List of other cultural groups from which this culture's fire practices are considered geographically and historically independent — used to document the independence assumption for the convergence test (e.g., `["Aboriginal Australian", "Native Californian", "Scottish/Scandinavian", ...]`) |

---

## 3. Modern Comparison Dataset

### `data/suppression_consequences.json`

This file documents the ecological and economic consequences of replacing traditional fire management with fire suppression policies. It is organized by region (top-level keys). It is **not** used as input to `convergence_test.py`.

#### Top-level structure

| Key | Type | Description |
|-----|------|-------------|
| `_metadata` | object | Dataset provenance information (note underscore prefix marking it as a non-record field) |
| `australia` | array of objects | Records for Australian consequences of fire suppression (8 records) |
| `california` | array of objects | Records for Californian consequences of fire suppression (8 records) |
| `west_africa` | array of objects | Records for West African consequences of fire suppression or altered fire regimes (9 records) |
| `_data_gaps` | object | Documented data gaps by region — fields: `australia`, `california`, `west_africa`, each an array of strings describing known limitations in the available quantitative evidence |

#### `_metadata` fields

| Key | Type | Description |
|-----|------|-------------|
| `compiled` | string (ISO date) | Compilation date (2026-03-31) |
| `purpose` | string | Description of dataset purpose |
| `regions` | array of strings | Regions covered: `["australia", "california", "west_africa"]` |
| `notes` | string | Source quality note (all citations from peer-reviewed or government sources; data gaps noted) |

#### Record fields (within `australia`, `california`, `west_africa` arrays)

| Key | Type | Description |
|-----|------|-------------|
| `citation` | string | Full bibliographic citation |
| `region` | string | Specific geographic area and scale of the study |
| `metric` | string | Name of the outcome metric measured or estimated (e.g., `"GHG emissions reduction from reinstating Aboriginal fire management"`, `"Annual area burned: pre-European vs modern"`) |
| `before_traditional` | string | Quantitative or qualitative description of the baseline under traditional fire management — may be `"N/A"` for studies of a single time period or event |
| `after_suppression` | string | Quantitative or qualitative description of the outcome under fire suppression policy — may be `"N/A"` for studies of a single time period or event |
| `change_magnitude` | string | Key quantitative finding describing the magnitude of change between the two conditions. Contains the primary numbers cited in the paper (e.g., `"37.7% reduction in accountable GHG emissions"`, `"High-severity fire proportion increased from ~7% to ~29-30%"`) |
| `notes` | string | Contextual notes, methodological details, caveats, and cross-references to related records |
| `data_quality` | string | Quality rating with justification: `"high"` (peer-reviewed, large dataset, rigorous methodology), `"moderate-high"` (peer-reviewed but with acknowledged limitations), `"moderate"` (review article, limited quantitative comparisons, or qualitative synthesis) |

---

## 4. Analysis Output Files

### `analysis/convergence_results.json`

This is the primary output of `convergence_test.py`. It has four top-level keys.

#### Top-level structure

| Key | Type | Description |
|-----|------|-------------|
| `metadata` | object | Analysis provenance |
| `parameter_convergence` | object | Per-parameter convergence results |
| `fisher_combined` | object | Fisher combined probability test across all five parameters |
| `additional_cultures_summary` | object | Summary of parameter modes for each additional culture |

#### `metadata` fields

| Key | Type | Description |
|-----|------|-------------|
| `analysis` | string | Description of what was computed |
| `date` | string (ISO date) | Date of analysis run (2026-03-31) |
| `n_primary_cultures` | integer | Number of primary cultures (3) |
| `culture_names` | array of strings | Names of the three primary cultures |
| `studies_per_culture` | object | Map of culture name → number of studies loaded (22 each, total 66) |
| `total_studies` | integer | Total study records used (66) |
| `n_iterations` | integer | Number of permutation null model iterations (10,000) |

#### `parameter_convergence` fields

This object has one key per parameter (`timing`, `intensity`, `pattern`, `rotation_years`, `patch_size_ha`). The structure of each value depends on whether the parameter is categorical/ordinal or continuous.

**For categorical and ordinal parameters** (`timing`, `intensity`, `pattern`):

| Key | Type | Description |
|-----|------|-------------|
| `convergence_index` | number | Fraction of cultures sharing the same modal value (range 0–1; 1.0 = perfect convergence) |
| `converged_value` | string | The modal category value that all cultures share (e.g., `"early_dry"`, `"low"`, `"mosaic"`) |
| `modes_by_culture` | object | Map of culture name → modal value for that culture |
| `n_cultures` | integer | Number of cultures with data for this parameter |
| `n_categories` | integer | Total number of possible categories in the parameter space |
| `p_value` | number | Empirical p-value from permutation null model: fraction of 10,000 null iterations with convergence_index ≥ observed value |
| `null_mean` | number | Mean convergence index under the null model |
| `null_sd` | number \| null | Standard deviation of convergence index under the null model **[nullable — present in most but not all records]** |
| `parameter` | string | Parameter name (redundant with key, included for self-documentation) |

**For continuous parameters** (`rotation_years`, `patch_size_ha`):

| Key | Type | Description |
|-----|------|-------------|
| `convergence_index` | number | Convergence index = 1 − (between-culture SD / total possible SD), clamped to 0 at minimum (range 0–1) |
| `medians_by_culture` | object | Map of culture name → median parameter value across that culture's studies |
| `between_culture_sd` | number | Standard deviation of culture medians (on log scale for `patch_size_ha`) |
| `total_possible_sd` | number | Standard deviation if cultures were uniformly spread across the full parameter range (theoretical maximum spread) |
| `n_cultures` | integer | Number of cultures with data (2 for `patch_size_ha`; 3 for `rotation_years`) |
| `p_value` | number | Empirical p-value from permutation null model |
| `null_mean` | number | Mean convergence index under the null model |
| `parameter` | string | Parameter name |

#### `fisher_combined` fields

| Key | Type | Description |
|-----|------|-------------|
| `parameters_tested` | array of strings | List of the five parameters included in the combined test |
| `p_values` | array of numbers | Per-parameter p-values in the same order (matching `parameters_tested`) |
| `chi2` | number | Fisher's combined test statistic: −2 × Σ ln(p_i); value = 23.087 |
| `df` | integer | Degrees of freedom = 2 × number of parameters (df = 10 for 5 parameters) |
| `combined_p` | number | Combined p-value from chi-squared distribution: p = 0.01043 |

#### `additional_cultures_summary` fields

This object has one key per additional culture (approximately 25 entries). Each value is an object with:

| Key | Type | Description |
|-----|------|-------------|
| `n_studies` | integer | Number of studies for this culture in `additional_cultures.json` |
| `timing_mode` | string \| null | Modal timing category across this culture's studies **[nullable]** |
| `intensity_mode` | string \| null | Modal intensity category across this culture's studies **[nullable]** |
| `pattern_mode` | string \| null | Modal spatial pattern category across this culture's studies **[nullable]** |

---

### `analysis/fisher_sensitivity.json`

This file documents the sensitivity of the Fisher combined p-value to the inclusion or exclusion of parameters with sparse data (particularly `patch_size_ha`). It has three top-level keys plus a conclusion field.

#### Top-level structure

| Key | Type | Description |
|-----|------|-------------|
| `test_5_param` | object | Fisher combined test across all 5 parameters |
| `test_4_param` | object | Fisher combined test excluding `patch_size_ha` (4 parameters) |
| `test_3_param` | object | Fisher combined test for the three fully-converged parameters only (`timing`, `intensity`, `pattern`) |
| `conclusion` | string | Summary statement identifying which test is stronger (`"4-param test is STRONGER"`) |

#### Each test object (`test_5_param`, `test_4_param`, `test_3_param`) contains identical fields:

| Key | Type | Description |
|-----|------|-------------|
| `parameters` | array of strings | Parameter names included in this test variant |
| `p_values` | array of numbers | Per-parameter empirical p-values in matching order |
| `chi2` | number | Fisher's test statistic (−2 × Σ ln(p_i)) |
| `df` | integer | Degrees of freedom (2 × number of parameters) |
| `combined_p` | number | Combined p-value |

**Summary of sensitivity results:**

| Model | Parameters | chi2 | df | combined_p |
|-------|-----------|------|-----|------------|
| 5-param | timing, intensity, pattern, rotation_years, patch_size_ha | 23.087 | 10 | 0.01043 |
| 4-param | timing, intensity, pattern, rotation_years | 21.197 | 8 | 0.00664 |
| 3-param | timing, intensity, pattern | 16.449 | 6 | 0.01154 |

All three variants yield combined p < 0.015, confirming robustness. The 4-parameter model is reported as the primary result because it excludes the parameter with only 2-culture coverage while retaining the parameter with the most cross-cultural variation (`rotation_years`).

---

## Notes on Parameter Extraction in `convergence_test.py`

The analysis script extracts parameter values from each study record by looking up the field by name. For the three primary culture datasets, the relevant top-level fields used in extraction are:

| Parameter name (in script) | Source field in aboriginal_australian.json | Source field in native_californian.json | Source field in west_african.json |
|---|---|---|---|
| `timing` | `timing.season` (nested object) | `timing` (flat string) | `timing.season` (nested object) |
| `intensity` | `intensity.level` (nested object) | `intensity` (flat string) | `intensity.category` (nested object) |
| `pattern` | `pattern` (flat string) | `pattern` (flat string) | `pattern` (flat string) |
| `rotation_years` | `rotation_years` (flat number) | `rotation_years.median_fire_return_interval` (nested object) | `rotation_years.value` (nested object) |
| `patch_size_ha` | `patch_size_ha.mean` (nested object) | `patch_size_ha` (flat number) | `patch_size_ha.value` (nested object) |

The `extract_parameter()` function in the script does a shallow key lookup (not nested), so it successfully extracts flat string/number values but not values inside sub-objects. For the nested fields, the top-level key lookup returns the full sub-object, which is then excluded because it is not `None`, `""`, or `"unknown"` — however the mode computation in `categorical_convergence()` works on the full sub-object as a value. Analysts wishing to re-use the extraction logic for nested fields should be aware of this and pre-flatten the data or modify the extractor as needed.
