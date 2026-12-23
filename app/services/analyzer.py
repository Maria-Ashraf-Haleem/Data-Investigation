
import pandas as pd
from scipy.stats import skew, kurtosis


def get_dataset_summary(df):
    numeric = df.select_dtypes(include="number")
    categorical = df.select_dtypes(
        include=["object", "category", "string", "bool"]
    )

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "numeric_count": len(numeric.columns),
        "categorical_count": len(categorical.columns),
        "missing": int(df.isna().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "memory_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 2
        )
    }


def get_descriptive_statistics(df):
    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        return None

    statistics = numeric.describe().T
    statistics["median"] = numeric.median()

    modes = numeric.mode(dropna=True)

    if not modes.empty:
        statistics["mode"] = modes.iloc[0]
    else:
        statistics["mode"] = float("nan")

    statistics["skewness"] = numeric.apply(
        lambda column: skew(column.dropna())
        if column.dropna().nunique() > 2 else None
    )

    statistics["kurtosis"] = numeric.apply(
        lambda column: kurtosis(column.dropna())
        if column.dropna().nunique() > 3 else None
    )

    return statistics.round(3)


def get_frequency_distributions(df, columns, limit=20):
    results = {}

    for column in columns:
        if column not in df.columns:
            continue

        frequencies = df[column].value_counts(
            dropna=False
        ).head(limit)

        results[column] = pd.DataFrame({
            "Value": frequencies.index.astype(str),
            "Count": frequencies.values,
            "Percentage": (
                frequencies.values / len(df) * 100
            ).round(2) if len(df) else 0
        })

    return results


def get_group_analysis(df, group_column, value_column, aggregation):
    if group_column not in df.columns:
        raise ValueError("Invalid grouping column.")

    if value_column not in df.columns:
        raise ValueError("Invalid value column.")

    allowed = {
        "count", "sum", "mean", "median", "min", "max", "std"
    }

    if aggregation not in allowed:
        raise ValueError("Invalid aggregation method.")

    if aggregation != "count" and not pd.api.types.is_numeric_dtype(
        df[value_column]
    ):
        raise ValueError("Selected aggregation requires a numeric column.")

    grouped = df.groupby(
        group_column,
        dropna=False
    )[value_column]

    if aggregation == "count":
        result = grouped.count()
    else:
        result = grouped.agg(aggregation)

    return result.sort_values(
        ascending=False
    ).head(30).reset_index(name="Result")


def get_correlation_matrix(df, method="pearson"):
    if method not in {"pearson", "spearman", "kendall"}:
        raise ValueError("Invalid correlation method.")

    numeric = df.select_dtypes(include="number")

    if numeric.shape[1] < 2:
        return None

    return numeric.corr(method=method).round(3)
