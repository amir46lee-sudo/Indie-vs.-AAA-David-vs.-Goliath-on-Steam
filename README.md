# Indie vs. AAA: David vs. Goliath on Steam

## The question
Do indie games get better reviews than big-budget AAA games, and what else separates them?

## Data
- Steam games dataset from Kaggle (`games.csv`, 156,468 games; not stored in this repo).
- SteamSpy API as the external source (planned, Bruno; not added yet).

## How we define the groups
- **Indie:** the game lists "Indie" as a genre.
- **AAA:** not indie, and from a big publisher (list in the notebook).
- **Other:** everything else; not part of the comparison.

Limits: there is no official AAA definition, "Indie" is self-declared, and the publisher list is hand-made.

## Findings so far
- **H1 (indie games score higher): not supported.** With 50+ reviews, the median share of positive reviews is 82.6% for Indie (n=20,750) and 83.1% for AAA (n=1,155), Mann-Whitney p=0.46.
- **H2 (higher price does not mean higher rating): supported in practice.** All price/score correlations are between -0.14 and 0.13.
- H3 (players and growth) and H4 (genres): in progress (Bruno).

## How to run
1. Open `notebook_continued.ipynb` in Google Colab.
2. Put `games.csv` in your Google Drive at `MyDrive/indie-vs-aaa/data/`.
3. Choose Runtime, then Run all.

## Tech stack
Python, pandas, NumPy, SciPy, Matplotlib, Seaborn, Google Colab.

## Team
Amir and Bruno.
