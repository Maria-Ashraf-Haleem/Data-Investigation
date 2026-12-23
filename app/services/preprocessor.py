
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, MinMaxScaler


def preprocess_dataset(df, options):
    processed = df.copy(deep=True)

    missing_strategy = options.get("missing_strategy", "keep")
    missing_columns = options.get("missing_columns", [])
    encoding_method = options.get("encoding_method", "none")
    encoding_columns = options.get("encoding_columns", [])
    scaling_method = options.get("scaling_method", "none")
    scaling_columns = options.get("scaling_columns", [])

    allowed_missing = {
        "keep", "drop_rows", "mean", "median", "mode", "constant"
    }

    allowed_encoding = {"none", "label", "onehot"}
    allowed_scaling = {"none", "standard", "minmax"}

    if missing_strategy not in allowed_missing:
        raise ValueError("Invalid missing value strategy.")

    if encoding_method not in allowed_encoding:
        raise ValueError("Invalid encoding method.")

    if scaling_method not in allowed_scaling:
        raise ValueError("Invalid scaling method.")

    if not set(missing_columns).issubset(processed.columns):
        raise ValueError("Invalid missing value columns.")

    if not set(encoding_columns).issubset(processed.columns):
        raise ValueError("Invalid encoding columns.")

    numeric_columns = processed.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = processed.select_dtypes(
        include=["object", "category", "string", "bool"]
    ).columns.tolist()

    if not set(scaling_columns).issubset(numeric_columns):
        raise ValueError("Scaling requires numeric columns.")

    if not set(encoding_columns).issubset(categorical_columns):
        raise ValueError("Encoding requires categorical columns.")

    if missing_strategy != "keep":
        if not missing_columns:
            raise ValueError("Select columns for missing value treatment.")

        for column in missing_columns:
            if missing_strategy == "drop_rows":
                processed = processed.dropna(subset=[column])

            elif missing_strategy == "mean":
                if not pd.api.types.is_numeric_dtype(processed[column]):
                    raise ValueError(
                        f"Mean requires a numeric column: {column}"
                    )
                value = processed[column].mean()

                if pd.notna(value):
                    processed[column] = processed[column].fillna(value)

            elif missing_strategy == "median":
                if not pd.api.types.is_numeric_dtype(processed[column]):
                    raise ValueError(
                        f"Median requires a numeric column: {column}"
                    )
                value = processed[column].median()

                if pd.notna(value):
                    processed[column] = processed[column].fillna(value)

            elif missing_strategy == "mode":
                modes = processed[column].mode(dropna=True)

                if not modes.empty:
                    processed[column] = processed[column].fillna(
                        modes.iloc[0]
                    )

            elif missing_strategy == "constant":
                processed[column] = processed[column].fillna(
                    options.get("fill_value", "Unknown")
                )

    for column in encoding_columns:
        if processed[column].isna().any():
            raise ValueError(
                f"Handle missing values in {column} before encoding."
            )

    for column in scaling_columns:
        if processed[column].isna().any():
            raise ValueError(
                f"Handle missing values in {column} before scaling."
            )

    encoding_details = {}

    if encoding_method == "label":
        for column in encoding_columns:
            encoder = LabelEncoder()

            processed[column] = encoder.fit_transform(
                processed[column].astype(str)
            )

            encoding_details[column] = {
                str(label): int(index)
                for index, label in enumerate(encoder.classes_)
            }

    elif encoding_method == "onehot" and encoding_columns:
        processed = pd.get_dummies(
            processed,
            columns=encoding_columns,
            dtype=int
        )

    scaling_details = {}

    if scaling_columns and scaling_method != "none":
        scaler = (
            StandardScaler()
            if scaling_method == "standard"
            else MinMaxScaler()
        )

        processed[scaling_columns] = scaler.fit_transform(
            processed[scaling_columns]
        )

        scaling_details = {
            "method": scaling_method,
            "columns": scaling_columns
        }

    summary = {
        "original_rows": len(df),
        "final_rows": len(processed),
        "original_columns": len(df.columns),
        "final_columns": len(processed.columns),
        "missing_before": int(df.isna().sum().sum()),
        "missing_after": int(processed.isna().sum().sum()),
        "encoding_method": encoding_method,
        "encoding_columns": encoding_columns,
        "encoding_details": encoding_details,
        "scaling_details": scaling_details,
        "missing_strategy": missing_strategy
    }

    return processed, summary
