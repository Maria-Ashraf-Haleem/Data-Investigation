
import pandas as pd
import pytest

from app.services.data_quality import generate_quality_report
from app.services.type_detector import (
    detect_column_types,
    apply_detected_types
)
from app.services.data_filter import filter_dataset


def test_quality_report():
    df = pd.DataFrame({
        "Age": [20, 30, None],
        "City": ["Cairo", "Alex", "Cairo"]
    })

    report = generate_quality_report(df)

    assert report["rows"] == 3
    assert report["columns"] == 2
    assert report["missing_total"] == 1
    assert report["quality_score"] < 100


def test_detect_numeric_type():
    df = pd.DataFrame({
        "Age": ["20", "30", "40"]
    })

    results = detect_column_types(df)

    assert results[0]["suggested_type"] == "Numeric"


def test_detect_boolean_type():
    df = pd.DataFrame({
        "Active": ["Yes", "No", "Yes"]
    })

    results = detect_column_types(df)

    assert results[0]["suggested_type"] == "Boolean"


def test_apply_numeric_conversion():
    df = pd.DataFrame({
        "Age": ["20", "30", "40"]
    })

    result = apply_detected_types(
        df,
        {"Age": "Numeric"}
    )

    assert pd.api.types.is_numeric_dtype(result["Age"])


def test_apply_boolean_conversion():
    df = pd.DataFrame({
        "Active": ["Yes", "No", "Yes"]
    })

    result = apply_detected_types(
        df,
        {"Active": "Boolean"}
    )

    assert result["Active"].tolist() == [
        True, False, True
    ]


def test_filter_greater_than():
    df = pd.DataFrame({
        "Age": [20, 30, 40]
    })

    result = filter_dataset(
        df, "Age", "greater", "25"
    )

    assert result["Age"].tolist() == [30, 40]


def test_filter_between():
    df = pd.DataFrame({
        "Age": [20, 30, 40, 50]
    })

    result = filter_dataset(
        df, "Age", "between", "25", "45"
    )

    assert result["Age"].tolist() == [30, 40]


def test_filter_contains():
    df = pd.DataFrame({
        "City": ["Cairo", "Alex", "New Cairo"]
    })

    result = filter_dataset(
        df, "City", "contains", "cairo"
    )

    assert len(result) == 2


def test_filter_missing():
    df = pd.DataFrame({
        "Age": [20, None, 40]
    })

    result = filter_dataset(
        df, "Age", "is_missing"
    )

    assert len(result) == 1
    assert result["Age"].isna().all()


def test_invalid_filter_column():
    df = pd.DataFrame({
        "Age": [20, 30]
    })

    with pytest.raises(ValueError):
        filter_dataset(
            df, "Unknown", "greater", "20"
        )


def test_original_data_unchanged():
    df = pd.DataFrame({
        "Age": [20, 30, 40]
    })

    original = df.copy()

    filter_dataset(
        df, "Age", "greater", "25"
    )

    pd.testing.assert_frame_equal(df, original)
