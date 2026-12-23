
import pandas as pd

from app.services.analyzer import (
    get_dataset_summary,
    get_descriptive_statistics,
    get_frequency_distributions,
    get_group_analysis,
    get_correlation_matrix
)


def test_dataset_summary():
    df = pd.DataFrame({
        "Age": [20, 30, 40],
        "City": ["Cairo", "Alex", "Cairo"]
    })

    result = get_dataset_summary(df)

    assert result["rows"] == 3
    assert result["columns"] == 2
    assert result["numeric_count"] == 1
    assert result["categorical_count"] == 1


def test_descriptive_statistics():
    df = pd.DataFrame({
        "Age": [20, 30, 40]
    })

    result = get_descriptive_statistics(df)

    assert result.loc["Age", "mean"] == 30
    assert result.loc["Age", "median"] == 30


def test_empty_numeric_statistics():
    df = pd.DataFrame({
        "Name": ["Ahmed", "Sara"]
    })

    assert get_descriptive_statistics(df) is None


def test_frequency_distribution():
    df = pd.DataFrame({
        "City": ["Cairo", "Alex", "Cairo"]
    })

    result = get_frequency_distributions(df, ["City"])

    assert result["City"].iloc[0]["Count"] == 2


def test_group_analysis():
    df = pd.DataFrame({
        "City": ["Cairo", "Cairo", "Alex"],
        "Sales": [100, 200, 150]
    })

    result = get_group_analysis(
        df, "City", "Sales", "mean"
    )

    assert result.iloc[0]["Result"] == 150


def test_correlation_matrix():
    df = pd.DataFrame({
        "Age": [20, 30, 40],
        "Salary": [1000, 2000, 3000]
    })

    result = get_correlation_matrix(df)

    assert result.shape == (2, 2)
    assert result.loc["Age", "Salary"] == 1.0


def test_invalid_aggregation():
    df = pd.DataFrame({
        "City": ["Cairo"],
        "Sales": [100]
    })

    try:
        get_group_analysis(df, "City", "Sales", "invalid")
        assert False
    except ValueError:
        assert True
