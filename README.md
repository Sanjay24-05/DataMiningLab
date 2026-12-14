# Data Mining Lab — Sports Analytics

**Topic:** Building a football match and player performance data warehouse and applying data mining techniques to discover winning patterns, player associations, and match outcome predictions.

## Dataset
[European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) (Kaggle, Hugo Mathien): about 26k matches, 11k players and 184k FIFA rating snapshots across 11 European leagues, 2008/09 – 2015/16.

The original `database.sqlite` (313 MB) is too large for GitHub, so it was exported to CSV:

| File | Rows | Description |
|---|---|---|
| `csv/matches.csv` | 25,979 | Teams, goals, lineups (player IDs), Bet365 odds |
| `csv/teams.csv` | 299 | Team names |
| `csv/team_attributes.csv` | 1,458 | FIFA team tactics ratings |
| `csv/players.csv` | 11,060 | Player name, birthday, height, weight |
| `csv/player_attributes.csv.gz` | 183,978 | FIFA player ratings over time (gzip CSV; `pd.read_csv` reads it directly) |
| `csv/leagues.csv`, `csv/countries.csv` | 11 each | Lookups |

`football_csv.zip` contains the same `csv/` folder, for uploading to Colab.
`scripts/sqlite_to_csv.py` regenerates the CSVs from the original SQLite file.

## Notebooks
- **`Football_Preprocessing.ipynb`**: run locally (Jupyter / VS Code) next to the `csv/` folder.
- **`Football_Preprocessing_Colab.ipynb`**: open in Google Colab and upload `football_csv.zip` when the first cell asks for it.

### Part 1 contents
**a. Basic understanding of the data:** loading, DataFrame creation, head/tail, info, size, statistics, data types, unique values, null values, handling missing values (fill with zero / next / previous, plus mean and mode), and data integration with `merge`.

**b. Binning:** equal width (`pd.cut`), equal frequency (`pd.qcut`), and `KBinsDiscretizer` (uniform / quantile / kmeans).

### Part 2 – `Football_Preprocessing_Part2.ipynb`
Runs locally or in Google Colab as is: if the `csv/` folder is missing, the first code cell clones this repo to get the data (no upload needed).

- **a. Normalization:** Min-Max, Z-score and Robust Scaling (manual formula + sklearn).
- **b. Chi-square test:** league vs match result, preferred foot vs rating level.
- **c. Outlier analysis using IQR:** goals per match and player weight, with box plots.
- **d. PCA:** 33 player skill attributes reduced to principal components.
- **e. Histogram:** ratings, home vs away goals, multiple features.
- **f. Sampling:** simple random (with/without replacement), systematic, stratified and cluster sampling.

Requirements: `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `scipy`.
