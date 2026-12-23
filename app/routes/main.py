
import os

from flask import Blueprint, render_template, session, flash, redirect, url_for, current_app

from app.services.data_loader import load_dataset
from app.services.data_profiler import profile_dataset
from app.services.analyzer import get_descriptive_statistics, get_dataset_summary


main_bp = Blueprint("main", __name__)


def get_current_dataset():
    upload_id = session.get("upload_id")

    if not upload_id:
        return None

    path = os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}.pkl"
    )

    if not os.path.exists(path):
        return None

    return load_dataset(path)


@main_bp.get("/")
def home():
    return render_template("index.html")


@main_bp.get("/dashboard")
def dashboard():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    summary = get_dataset_summary(df)
    profile = profile_dataset(df)

    return render_template(
        "dashboard.html",
        summary=summary,
        profile=profile,
        dataset_name=session.get("dataset_name", "Dataset")
    )


@main_bp.get("/explorer")
def explorer():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category", "string", "bool"]
    ).columns.tolist()

    column_details = []

    for column in df.columns:
        column_details.append({
            "name": str(column),
            "type": str(df[column].dtype),
            "category": (
                "Numerical"
                if column in numeric_columns
                else "Categorical"
            ),
            "non_null": int(df[column].count()),
            "missing": int(df[column].isna().sum()),
            "unique": int(df[column].nunique())
        })

    statistics = get_descriptive_statistics(df)

    return render_template(
        "explorer.html",
        dataset_name=session.get("dataset_name", "Dataset"),
        rows=len(df),
        columns=len(df.columns),
        numeric_columns=numeric_columns,
        categorical_columns=categorical_columns,
        column_details=column_details,
        first_rows=df.head(10).to_html(
            classes="data-table",
            index=False,
            border=0
        ),
        last_rows=df.tail(10).to_html(
            classes="data-table",
            index=False,
            border=0
        ),
        statistics=statistics.to_html(
            classes="data-table",
            border=0
        ) if statistics is not None else None
    )
