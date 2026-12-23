
import re

import pandas as pd


IDENTIFIER_KEYWORDS = {
    "id", "code", "phone", "mobile",
    "postal", "zip", "account"
}


def detect_column_types(df):
    results = []

    for column in df.columns:
        series = df[column]
        current_type = str(series.dtype)
        suggested_type = current_type
        confidence = 100
        reason = "Current data type is already suitable."

        if pd.api.types.is_bool_dtype(series):
            suggested_type = "Boolean"

        elif pd.api.types.is_numeric_dtype(series):
            suggested_type = "Numeric"

        elif pd.api.types.is_datetime64_any_dtype(series):
            suggested_type = "Datetime"

        else:
            values = series.dropna().astype(str).str.strip()
            tokens = set(
                re.split(r"[^a-z0-9]+", str(column).lower())
            )

            if values.empty:
                suggested_type = "Text"
                confidence = 0
                reason = "Column contains no usable values."

            elif tokens.intersection(IDENTIFIER_KEYWORDS):
                suggested_type = "Text"
                confidence = 100
                reason = "Column name suggests an identifier."

            else:
                normalized = values.str.lower()

                boolean_values = {
                    "true", "false", "yes", "no",
                    "0", "1", "y", "n"
                }

                if normalized.isin(boolean_values).all():
                    suggested_type = "Boolean"
                    confidence = 100
                    reason = "Values match common boolean representations."

                else:
                    numeric_values = pd.to_numeric(
                        values.str.replace(",", "", regex=False),
                        errors="coerce"
                    )

                    numeric_ratio = numeric_values.notna().mean()

                    if numeric_ratio >= 0.95:
                        suggested_type = "Numeric"
                        confidence = round(numeric_ratio * 100, 2)
                        reason = "Most non-missing values are numeric."

                    else:
                        date_values = pd.to_datetime(
                            values,
                            errors="coerce",
                            format="mixed"
                        )

                        date_ratio = date_values.notna().mean()

                        if date_ratio >= 0.95:
                            suggested_type = "Datetime"
                            confidence = round(date_ratio * 100, 2)
                            reason = "Most non-missing values are dates."

                        else:
                            suggested_type = "Text"
                            confidence = round(
                                (1 - max(numeric_ratio, date_ratio)) * 100,
                                2
                            )
                            reason = "Values are mainly textual or mixed."

        results.append({
            "column": str(column),
            "current_type": current_type,
            "suggested_type": suggested_type,
            "confidence": confidence,
            "reason": reason
        })

    return results


def apply_detected_types(df, selected_types):
    converted = df.copy(deep=True)

    allowed_types = {
        "Numeric", "Boolean", "Datetime", "Text"
    }

    for column, target_type in selected_types.items():
        if column not in converted.columns:
            raise ValueError(f"Invalid column: {column}")

        if target_type not in allowed_types:
            raise ValueError("Invalid target data type.")

        if target_type == "Numeric":
            converted[column] = pd.to_numeric(
                converted[column].astype("string").str.replace(
                    ",", "", regex=False
                ),
                errors="coerce"
            )

        elif target_type == "Datetime":
            converted[column] = pd.to_datetime(
                converted[column],
                errors="coerce",
                format="mixed"
            )

        elif target_type == "Boolean":
            mapping = {
                "true": True,
                "yes": True,
                "1": True,
                "y": True,
                "false": False,
                "no": False,
                "0": False,
                "n": False
            }

            converted[column] = converted[column].map(
                lambda value: (
                    mapping.get(str(value).strip().lower())
                    if pd.notna(value) else None
                )
            ).astype("boolean")

        elif target_type == "Text":
            converted[column] = converted[column].astype("string")

    return converted
