
import pandas as pd


def generate_quality_report(df):
    rows = len(df)
    columns = len(df.columns)
    total_cells = rows * columns

    missing = df.isna().sum()
    missing_total = int(missing.sum())
    duplicate_rows = int(df.duplicated().sum())

    missing_percentage = (
        missing_total / total_cells * 100
        if total_cells else 0
    )

    duplicate_percentage = (
        duplicate_rows / rows * 100
        if rows else 0
    )

    completeness = (
        100 - missing_percentage
        if total_cells else 0
    )

    quality_score = (
        max(
            0,
            100
            - missing_percentage * 0.6
            - duplicate_percentage * 0.4
        )
        if total_cells else 0
    )

    column_report = []

    for column in df.columns:
        unique_count = int(df[column].nunique())
        missing_count = int(df[column].isna().sum())

        column_report.append({
            "name": str(column),
            "type": str(df[column].dtype),
            "missing": missing_count,
            "missing_percentage": round(
                missing_count / rows * 100, 2
            ) if rows else 0,
            "unique": unique_count,
            "unique_percentage": round(
                unique_count / rows * 100, 2
            ) if rows else 0,
            "constant": unique_count <= 1
        })

    constant_columns = [
        item["name"]
        for item in column_report
        if item["constant"]
    ]

    high_cardinality_columns = [
        item["name"]
        for item in column_report
        if item["unique_percentage"] >= 90
    ]

    recommendations = []

    if missing_total:
        recommendations.append(
            "Review missing values and choose a suitable imputation strategy."
        )

    if duplicate_rows:
        recommendations.append(
            "Review duplicate rows before deciding whether to remove them."
        )

    if constant_columns:
        recommendations.append(
            "Review constant columns because they provide limited analytical information."
        )

    if high_cardinality_columns:
        recommendations.append(
            "Review high-cardinality columns before encoding or grouping."
        )

    if not recommendations:
        recommendations.append(
            "No major data quality issues were detected by the current checks."
        )

    return {
        "rows": rows,
        "columns": columns,
        "missing_total": missing_total,
        "duplicate_rows": duplicate_rows,
        "missing_percentage": round(missing_percentage, 2),
        "duplicate_percentage": round(duplicate_percentage, 2),
        "completeness": round(completeness, 2),
        "quality_score": round(quality_score, 2),
        "constant_columns": constant_columns,
        "high_cardinality_columns": high_cardinality_columns,
        "column_report": column_report,
        "recommendations": recommendations
    }
