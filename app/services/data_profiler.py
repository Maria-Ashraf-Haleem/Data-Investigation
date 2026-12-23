import pandas as pd


def profile_dataset(df):
    missing = df.isna().sum()

    columns = []

    for column in df.columns:
        columns.append({
            "name": str(column),
            "type": str(df[column].dtype),
            "non_null": int(df[column].count()),
            "missing": int(missing[column]),
            "missing_percentage": round(
                missing[column] / len(df) * 100, 2
            ) if len(df) else 0,
            "unique": int(df[column].nunique())
        })

    numeric_data = df.select_dtypes(include="number")

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "duplicates": int(df.duplicated().sum()),
        "missing_total": int(missing.sum().sum()),
        "memory_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 2
        ),
        "preview": df.head(10).to_html(
            classes="data-table",
            index=False,
            border=0
        ),
        "column_details": columns,
        "numeric_summary": numeric_data.describe().round(2).to_html(
            classes="data-table",
            border=0
        ) if not numeric_data.empty else None
    }