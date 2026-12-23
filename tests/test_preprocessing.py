
import pandas as pd
import pytest

from app.services.preprocessor import preprocess_dataset


def test_mean_imputation():
    df = pd.DataFrame({
        "Age": [20, 30, None]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "missing_strategy": "mean",
            "missing_columns": ["Age"]
        }
    )

    assert result["Age"].isna().sum() == 0
    assert result.loc[2, "Age"] == 25


def test_median_imputation():
    df = pd.DataFrame({
        "Age": [10, 20, 30, None]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "missing_strategy": "median",
            "missing_columns": ["Age"]
        }
    )

    assert result.loc[3, "Age"] == 20


def test_mode_imputation():
    df = pd.DataFrame({
        "City": ["Cairo", "Cairo", "Alex", None]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "missing_strategy": "mode",
            "missing_columns": ["City"]
        }
    )

    assert result["City"].isna().sum() == 0
    assert result.loc[3, "City"] == "Cairo"


def test_constant_imputation():
    df = pd.DataFrame({
        "City": ["Cairo", None]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "missing_strategy": "constant",
            "missing_columns": ["City"],
            "fill_value": "Unknown"
        }
    )

    assert result.loc[1, "City"] == "Unknown"


def test_label_encoding():
    df = pd.DataFrame({
        "City": ["Cairo", "Alex", "Cairo"]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "encoding_method": "label",
            "encoding_columns": ["City"]
        }
    )

    assert pd.api.types.is_integer_dtype(result["City"])
    assert len(summary["encoding_details"]["City"]) == 2


def test_onehot_encoding():
    df = pd.DataFrame({
        "City": ["Cairo", "Alex", "Cairo"]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "encoding_method": "onehot",
            "encoding_columns": ["City"]
        }
    )

    assert "City_Cairo" in result.columns
    assert "City_Alex" in result.columns
    assert "City" not in result.columns


def test_standard_scaling():
    df = pd.DataFrame({
        "Age": [10, 20, 30]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "scaling_method": "standard",
            "scaling_columns": ["Age"]
        }
    )

    assert abs(result["Age"].mean()) < 0.0001
    assert abs(result["Age"].std(ddof=0) - 1) < 0.0001


def test_minmax_scaling():
    df = pd.DataFrame({
        "Age": [10, 20, 30]
    })

    result, summary = preprocess_dataset(
        df,
        {
            "scaling_method": "minmax",
            "scaling_columns": ["Age"]
        }
    )

    assert result["Age"].min() == 0
    assert result["Age"].max() == 1


def test_original_data_is_unchanged():
    df = pd.DataFrame({
        "Age": [10, 20, 30]
    })

    original = df.copy()

    preprocess_dataset(
        df,
        {
            "scaling_method": "standard",
            "scaling_columns": ["Age"]
        }
    )

    pd.testing.assert_frame_equal(df, original)


def test_invalid_encoding_column():
    df = pd.DataFrame({
        "Age": [20, 30]
    })

    with pytest.raises(ValueError):
        preprocess_dataset(
            df,
            {
                "encoding_method": "label",
                "encoding_columns": ["Age"]
            }
        )


def test_missing_values_before_encoding():
    df = pd.DataFrame({
        "City": ["Cairo", None]
    })

    with pytest.raises(ValueError):
        preprocess_dataset(
            df,
            {
                "encoding_method": "label",
                "encoding_columns": ["City"]
            }
        )
