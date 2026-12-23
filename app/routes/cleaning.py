
import os
import uuid

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for
)

from app.services.data_loader import load_dataset, save_dataset
from app.services.data_cleaner import clean_dataset


cleaning_bp = Blueprint("cleaning", __name__)


def get_dataset_path(upload_id):
    return os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}.pkl"
    )


@cleaning_bp.get("/cleaning")
def cleaning_page():
    upload_id = session.get("upload_id")

    if not upload_id:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    path = get_dataset_path(upload_id)

    if not os.path.exists(path):
        flash("Dataset not found.", "error")
        return redirect(url_for("main.home"))

    df = load_dataset(path)

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    return render_template(
        "cleaning.html",
        dataset_name=session.get("dataset_name", "Dataset"),
        rows=len(df),
        columns=len(df.columns),
        missing=int(df.isna().sum().sum()),
        duplicates=int(df.duplicated().sum()),
        numeric_columns=numeric_columns
    )


@cleaning_bp.post("/cleaning/preview")
def cleaning_preview():
    upload_id = session.get("upload_id")

    if not upload_id:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    path = get_dataset_path(upload_id)

    if not os.path.exists(path):
        flash("Dataset not found.", "error")
        return redirect(url_for("main.home"))

    df = load_dataset(path)

    missing_strategy = request.form.get(
        "missing_strategy", "keep"
    )

    outlier_action = request.form.get(
        "outlier_action", "none"
    )

    allowed_missing = {
        "keep", "drop_rows", "mean",
        "median", "mode", "constant"
    }

    allowed_outliers = {
        "none", "cap", "remove"
    }

    if missing_strategy not in allowed_missing:
        flash("Invalid missing value strategy.", "error")
        return redirect(url_for("cleaning.cleaning_page"))

    if outlier_action not in allowed_outliers:
        flash("Invalid outlier action.", "error")
        return redirect(url_for("cleaning.cleaning_page"))

    selected_columns = request.form.getlist("outlier_columns")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not set(selected_columns).issubset(set(numeric_columns)):
        flash("Invalid numeric column selection.", "error")
        return redirect(url_for("cleaning.cleaning_page"))

    options = {
        "trim_text": request.form.get("trim_text") == "on",
        "remove_duplicates": request.form.get("remove_duplicates") == "on",
        "missing_strategy": missing_strategy,
        "fill_value": request.form.get("fill_value", "Unknown"),
        "outlier_action": outlier_action,
        "outlier_columns": selected_columns
    }

    cleaned, summary = clean_dataset(df, options)

    preview_id = uuid.uuid4().hex
    preview_path = os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}_{preview_id}_preview.pkl"
    )

    save_dataset(cleaned, preview_path)

    session["preview_id"] = preview_id

    return render_template(
        "cleaning_preview.html",
        summary=summary,
        preview=cleaned.head(10).to_html(
            classes="data-table",
            index=False,
            border=0
        )
    )


@cleaning_bp.post("/cleaning/apply")
def apply_cleaning():
    upload_id = session.get("upload_id")
    preview_id = session.get("preview_id")

    if not upload_id or not preview_id:
        flash("Please generate a cleaning preview first.", "error")
        return redirect(url_for("cleaning.cleaning_page"))

    preview_path = os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}_{preview_id}_preview.pkl"
    )

    if not os.path.exists(preview_path):
        flash("Cleaning preview expired. Please try again.", "error")
        return redirect(url_for("cleaning.cleaning_page"))

    cleaned = load_dataset(preview_path)

    final_path = get_dataset_path(upload_id)
    save_dataset(cleaned, final_path)

    os.remove(preview_path)

    session.pop("preview_id", None)

    flash("Dataset cleaning applied successfully.", "success")

    return redirect(url_for("upload.profile"))
