
import pandas as pd


def clean_dataset(df, options):
    cleaned = df.copy(deep=True)

    original_rows = len(cleaned)
    original_missing = int(cleaned.isna().sum().sum())
    original_duplicates = int(cleaned.duplicated().sum())

    if options.get("trim_text"):
        text_columns = cleaned.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:
            cleaned[column] = cleaned[column].map(
                lambda value: value.strip()
                if isinstance(value, str)
                else value
            )

    if options.get("remove_duplicates"):
        cleaned = cleaned.drop_duplicates().copy()

    missing_strategy = options.get("missing_strategy", "keep")
    filled_cells = 0

    if missing_strategy == "drop_rows":
        cleaned = cleaned.dropna().copy()

    elif missing_strategy in ["mean", "median", "mode", "constant"]:
        for column in cleaned.columns:
            missing_count = int(cleaned[column].isna().sum())

            if missing_count == 0:
                continue

            if missing_strategy == "mean":
                if pd.api.types.is_numeric_dtype(cleaned[column]):
                    value = cleaned[column].mean()
                else:
                    continue

            elif missing_strategy == "median":
                if pd.api.types.is_numeric_dtype(cleaned[column]):
                    value = cleaned[column].median()
                else:
                    continue

            elif missing_strategy == "mode":
                modes = cleaned[column].mode(dropna=True)
                if modes.empty:
                    continue
                value = modes.iloc[0]

            else:
                value = options.get("fill_value", "Unknown")

            if pd.notna(value):
                cleaned[column] = cleaned[column].fillna(value)
                filled_cells += missing_count

    outlier_action = options.get("outlier_action", "none")
    selected_columns = options.get("outlier_columns", [])

    outlier_count = 0

    numeric_columns = cleaned.select_dtypes(
        include="number"
    ).columns

    selected_columns = [
        column for column in selected_columns
        if column in numeric_columns
    ]

    for column in selected_columns:
        values = cleaned[column].dropna()

        if len(values) < 4:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        mask = (
            (cleaned[column] < lower) |
            (cleaned[column] > upper)
        )

        outlier_count += int(mask.sum())

        if outlier_action == "cap":
            cleaned[column] = cleaned[column].clip(
                lower=lower,
                upper=upper
            )

        elif outlier_action == "remove":
            cleaned = cleaned.loc[~mask].copy()

    final_missing = int(cleaned.isna().sum().sum())
    final_duplicates = int(cleaned.duplicated().sum())

    summary = {
        "original_rows": original_rows,
        "final_rows": len(cleaned),
        "rows_removed": original_rows - len(cleaned),
        "original_missing": original_missing,
        "final_missing": final_missing,
        "cells_filled": filled_cells,
        "original_duplicates": original_duplicates,
        "final_duplicates": final_duplicates,
        "duplicates_removed": original_duplicates - final_duplicates,
        "outliers_detected": outlier_count,
        "original_columns": len(df.columns),
        "final_columns": len(cleaned.columns)
    }

    return cleaned, summary
