
import pandas as pd


def filter_dataset(df, column, operator, value=None, second_value=None):
    if column not in df.columns:
        raise ValueError("Invalid filter column.")

    series = df[column]

    if operator == "is_missing":
        mask = series.isna()

    elif operator == "not_missing":
        mask = series.notna()

    elif operator == "equals":
        mask = series.astype(str) == str(value)

    elif operator == "contains":
        if not (
            pd.api.types.is_string_dtype(series)
            or series.dtype == object
            or isinstance(series.dtype, pd.CategoricalDtype)
        ):
            raise ValueError("Contains requires a text column.")

        mask = series.astype("string").str.contains(
            str(value),
            case=False,
            na=False,
            regex=False
        )

    elif operator in {
        "greater", "less", "between"
    }:
        numeric = pd.to_numeric(series, errors="coerce")

        try:
            first = float(value)

            if operator == "greater":
                mask = numeric > first

            elif operator == "less":
                mask = numeric < first

            else:
                second = float(second_value)

                if first > second:
                    raise ValueError(
                        "Minimum value must not exceed maximum value."
                    )

                mask = numeric.between(first, second)

        except (TypeError, ValueError) as error:
            raise ValueError(
                str(error) or "Enter valid numeric values."
            )

    elif operator in {"before", "after"}:
        dates = pd.to_datetime(series, errors="coerce")
        selected_date = pd.to_datetime(value, errors="coerce")

        if pd.isna(selected_date):
            raise ValueError("Enter a valid date.")

        if operator == "before":
            mask = dates < selected_date
        else:
            mask = dates > selected_date

    else:
        raise ValueError("Unsupported filter operation.")

    return df.loc[mask].copy()
