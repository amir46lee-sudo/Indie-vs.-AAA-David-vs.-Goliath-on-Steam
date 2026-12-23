# Indie vs. AAA: David vs. Goliath on Steam

Do indie games get better reviews than big-budget AAA games, and what else separates them? We analyzed **156,468 Steam games** to find out.

**[Open the notebook](notebook_continued.ipynb)** | **[Open it in Google Colab](https://colab.research.google.com/github/amir46lee-sudo/Indie-vs.-AAA-David-vs.-Goliath-on-Steam/blob/main/notebook_continued.ipynb)**

## Problem statement
AAA games have huge budgets, but indie games are often praised for their creativity. We test four hypotheses:

1. Indie games have higher review scores than AAA games.
2. A higher price does not mean a higher rating.
3. AAA games have far more players, but indie games are growing faster.
4. Some genres are dominated by indie games.

## Main findings

| Question | Answer | Key number |
|---|---|---|
| **H1:** Do indie games get better reviews? | **Not supported:** it's a tie | Median score 82.6% (indie, n=20,750) vs 83.1% (AAA, n=1,154), p = 0.46 |
| **H2:** Is a higher price *not* a sign of a higher rating? | **Supported** | All correlations between -0.14 and 0.13 |
| **H3:** Do AAA games have more players, while indie grows faster? | **Supported** | Median owners 10,000 vs 350,000. Yearly releases since 2015: 13.6x vs 1.7x |
| **H4:** Are some genres dominated by indie games? | **Supported** | Roguelikes are 10x more common in indie, casual games 6x |
| **Extra:** Where do players spend more time? | **AAA games** | Median playtime 3.6 vs 7.0 hours |

> **Players like indie and AAA games equally. What changes is how many people the games reach, how long people play, and which genres they choose.**

## Data sources
- **[Steam Games Dataset](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset)** by FronkonGames (Kaggle): `games.csv`, 156,468 games and 46 columns in the version we used (December 2026). The file is too big for this repository, so `download_data.py` downloads it.
- **[SteamSpy API](https://steamspy.com/api.php):** playtime for a random sample of 600 popular games (300 indie, 300 AAA). The notebook downloads it and joins it with our data using the game ID.

## How we define the groups
- **Indie:** the game lists "Indie" as a genre.
- **AAA:** not indie, and from a big publisher (the list is in the notebook).
- **Other:** everything else. These games are not part of the comparison.

## How to run the project
**1. Download the data.** In a new [Google Colab](https://colab.research.google.com) notebook, run:

```python
from google.colab import drive
drive.mount("/content/drive")

!wget -q https://raw.githubusercontent.com/amir46lee-sudo/Indie-vs.-AAA-David-vs.-Goliath-on-Steam/main/download_data.py
!python download_data.py
```

This saves `games.csv` in your Google Drive, in `MyDrive/indie-vs-aaa/data/`. You can also download it by hand from Kaggle and put it in that folder.

**2. Run the notebook.** [Open it in Colab](https://colab.research.google.com/github/amir46lee-sudo/Indie-vs.-AAA-David-vs.-Goliath-on-Steam/blob/main/notebook_continued.ipynb) and click **Runtime > Run all**.

The first run takes about 15 to 20 minutes, because SteamSpy only allows about one request per second. The answers are saved, so the next runs are much faster.

*Kaggle and SteamSpy update their data, so your numbers can be slightly different from ours.*

## What is in the notebook
1. Introduction
2. Data loading
3. Exploring the data and defining AAA
4. Cleaning (test versions, duplicates, dates, price outliers, missing values)
5. Hypotheses 1 to 4 (sections 5 to 8)
6. SteamSpy data and playtime (section 9)
7. Conclusion and recommendations (section 10)

## Limits
- There is no official AAA definition, "Indie" is a label chosen by the developer, and our publisher list is hand-made.
- Review and owner data are only reliable up to about 2024.
- Owners are estimates, and they are not the same as active players.
- The Kaggle dataset also uses SteamSpy for some of its data, so the two sources are not fully independent.
- Our results show links, not causes.

## Tech stack
Python, pandas, NumPy, SciPy, Matplotlib, Seaborn, Requests, Google Colab.

## Team
Amir and Bruno.
