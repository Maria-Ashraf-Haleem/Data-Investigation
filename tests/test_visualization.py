
import pandas as pd
import pytest

from app.services.visualizer import create_chart


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Age": [20, 25, 30, 35],
        "Salary": [1000, 2000, 3000, 4000],
        "City": ["Cairo", "Alex", "Cairo", "Giza"]
    })


@pytest.mark.parametrize(
    "chart_type",
    ["histogram", "bar", "pie", "box", "scatter", "line", "heatmap"]
)
def test_supported_charts(sample_data, chart_type):
    figure = create_chart(
        sample_data,
        chart_type,
        "Age",
        "Salary"
    )

    assert figure is not None
    assert len(figure.data) > 0


def test_invalid_chart(sample_data):
    with pytest.raises(ValueError):
        create_chart(sample_data, "invalid", "Age", "Salary")


def test_heatmap_without_enough_numeric_columns():
    df = pd.DataFrame({
        "Age": [20, 30, 40],
        "City": ["Cairo", "Alex", "Giza"]
    })

    with pytest.raises(ValueError):
        create_chart(df, "heatmap")
