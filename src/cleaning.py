"""Cleaning helpers for the Kaggle Steam games CSV.

Written for the common 'Steam Games Dataset' schema (AppID, Name, Release date,
Estimated owners, Price, Positive, Negative, Publishers, Developers, Genres, Tags,
Categories ...). Column names are matched case-insensitively with aliases, so a
slightly different file still works; missing optional columns are skipped.
"""
import numpy as np
import pandas as pd
from .labeling import label_group, has_indie_tag

ALIASES = {
    "appid": ["appid", "app_id", "steam_appid", "id"],
    "name": ["name", "title"],
    "release_date": ["release date", "release_date", "released"],
    "owners": ["estimated owners", "estimated_owners", "owners"],
    "price": ["price", "initial_price", "price_usd"],
    "positive": ["positive", "positive_ratings", "positive_reviews"],
    "negative": ["negative", "negative_ratings", "negative_reviews"],
    "publishers": ["publishers", "publisher"],
    "developers": ["developers", "developer"],
    "genres": ["genres", "genre"],
    "tags": ["tags", "steamspy_tags"],
    "categories": ["categories"],
}


def standardise_columns(df: pd.DataFrame) -> pd.DataFrame:
    lower = {c.lower().strip(): c for c in df.columns}
    rename = {}
    for std, opts in ALIASES.items():
        for o in opts:
            if o in lower:
                rename[lower[o]] = std
                break
    return df.rename(columns=rename)


def parse_owners(s):
    """'20000 - 50000' -> midpoint 35000. Single numbers pass through."""
    if pd.isna(s):
        return np.nan
    try:
        parts = [float(x.replace(",", "")) for x in str(s).split("-")]
        return float(np.mean(parts))
    except ValueError:
        return np.nan


def clean_steam(df_raw: pd.DataFrame, min_reviews: int = 50) -> tuple[pd.DataFrame, dict]:
    """Return (clean_df, log). log records row counts after every step."""
    log = {"raw_rows": len(df_raw)}
    df = standardise_columns(df_raw.copy())

    df["appid"] = pd.to_numeric(df["appid"], errors="coerce")
    df = df.dropna(subset=["appid"])
    df["appid"] = df["appid"].astype(int)
    log["after_bad_appid"] = len(df)

    df = df.drop_duplicates(subset="appid", keep="first")
    log["after_dedupe_appid"] = len(df)

    df["release_date"] = pd.to_datetime(df.get("release_date"), errors="coerce")
    df["release_year"] = df["release_date"].dt.year

    df["price"] = pd.to_numeric(df.get("price"), errors="coerce")
    df = df[(df["price"].isna()) | (df["price"] >= 0)]
    for c in ("positive", "negative"):
        df[c] = pd.to_numeric(df.get(c), errors="coerce").fillna(0)
    df["total_reviews"] = df["positive"] + df["negative"]
    df["review_score"] = np.where(df["total_reviews"] > 0, df["positive"] / df["total_reviews"] * 100, np.nan)

    if "owners" in df:
        df["owners_mid"] = df["owners"].map(parse_owners)

    df["group"] = df.get("publishers", pd.Series(index=df.index, dtype=object)).map(label_group)
    df["indie_tag"] = [
        has_indie_tag(g, t, c)
        for g, t, c in zip(df.get("genres", [None] * len(df)), df.get("tags", [None] * len(df)), df.get("categories", [None] * len(df)))
    ]
    log["after_basic_clean"] = len(df)

    df = df.dropna(subset=["price"])
    df = df[df["total_reviews"] >= min_reviews]  # score is noisy below ~50 reviews
    log[f"after_min_{min_reviews}_reviews"] = len(df)

    # price outliers: keep, but flag (>99.5th percentile); decide in notebook
    cap = df["price"].quantile(0.995)
    df["price_outlier"] = df["price"] > cap
    log["price_outlier_cap"] = float(cap)
    return df.reset_index(drop=True), log
