
import pandas as pd

from app.services.data_cleaner import clean_dataset


def test_remove_duplicates():
    df = pd.DataFrame({
        "Name": ["Ahmed", "Sara", "Ahmed"],
        "Age": [22, 25, 22]
    })

    cleaned, summary = clean_dataset(
        df,
        {
            "remove_duplicates": True,
            "missing_strategy": "keep"
        }
    )

    assert len(cleaned) == 2
    assert summary["duplicates_removed"] == 1
    assert len(df) == 3


def test_fill_missing_with_mean():
    df = pd.DataFrame({
        "Age": [20, 30, None]
    })

    cleaned, summary = clean_dataset(
        df,
        {
            "missing_strategy": "mean"
        }
    )

    assert cleaned["Age"].isna().sum() == 0
    assert cleaned.loc[2, "Age"] == 25


def test_drop_missing_rows():
    df = pd.DataFrame({
        "Name": ["Ahmed", None, "Sara"],
        "Age": [22, 25, 30]
    })

    cleaned, summary = clean_dataset(
        df,
        {
            "missing_strategy": "drop_rows"
        }
    )

    assert len(cleaned) == 2
    assert summary["rows_removed"] == 1


def test_trim_text():
    df = pd.DataFrame({
        "Name": [" Ahmed ", " Sara "]
    })

    cleaned, summary = clean_dataset(
        df,
        {
            "trim_text": True
        }
    )

    assert cleaned["Name"].tolist() == ["Ahmed", "Sara"]


def test_cap_outliers():
    df = pd.DataFrame({
        "Age": [20, 21, 22, 23, 24, 25, 100]
    })

    cleaned, summary = clean_dataset(
        df,
        {
            "outlier_action": "cap",
            "outlier_columns": ["Age"]
        }
    )

    assert cleaned["Age"].max() < 100
    assert summary["outliers_detected"] == 1


def test_keep_missing_values():
    df = pd.DataFrame({
        "Age": [20, None, 30]
    })

    cleaned, summary = clean_dataset(
        df,
        {
            "missing_strategy": "keep"
        }
    )

    assert cleaned["Age"].isna().sum() == 1
    assert len(cleaned) == 3
