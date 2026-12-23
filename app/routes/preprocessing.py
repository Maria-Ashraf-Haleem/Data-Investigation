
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
from app.services.preprocessor import preprocess_dataset


preprocessing_bp = Blueprint("preprocessing", __name__)


def get_dataset_path():
    upload_id = session.get("upload_id")

    if not upload_id:
        return None

    return os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}.pkl"
    )


@preprocessing_bp.get("/preprocessing")
def preprocessing_page():
    path = get_dataset_path()

    if not path or not os.path.exists(path):
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    df = load_dataset(path)

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category", "string", "bool"]
    ).columns.tolist()

    return render_template(
        "preprocessing.html",
        rows=len(df),
        columns=len(df.columns),
        missing_columns=[
            column for column in df.columns
            if df[column].isna().any()
        ],
        numeric_columns=numeric_columns,
        categorical_columns=categorical_columns
    )


@preprocessing_bp.post("/preprocessing/preview")
def preprocessing_preview():
    path = get_dataset_path()

    if not path or not os.path.exists(path):
        flash("Dataset not found. Please upload it again.", "error")
        return redirect(url_for("main.home"))

    df = load_dataset(path)

    options = {
        "missing_strategy": request.form.get(
            "missing_strategy", "keep"
        ),
        "missing_columns": request.form.getlist("missing_columns"),
        "fill_value": request.form.get("fill_value", "Unknown"),
        "encoding_method": request.form.get(
            "encoding_method", "none"
        ),
        "encoding_columns": request.form.getlist("encoding_columns"),
        "scaling_method": request.form.get(
            "scaling_method", "none"
        ),
        "scaling_columns": request.form.getlist("scaling_columns")
    }

    try:
        processed, summary = preprocess_dataset(df, options)

        preview_id = uuid.uuid4().hex

        preview_path = os.path.join(
            current_app.config["PROCESSED_FOLDER"],
            f"{session['upload_id']}_{preview_id}_preprocessing.pkl"
        )

        save_dataset(processed, preview_path)

        session["preprocessing_preview_id"] = preview_id

        return render_template(
            "preprocessing_preview.html",
            summary=summary,
            preview=processed.head(10).to_html(
                classes="data-table",
                index=False,
                border=0
            )
        )

    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("preprocessing.preprocessing_page"))


@preprocessing_bp.post("/preprocessing/apply")
def apply_preprocessing():
    upload_id = session.get("upload_id")
    preview_id = session.get("preprocessing_preview_id")

    if not upload_id or not preview_id:
        flash("Please generate a preprocessing preview first.", "error")
        return redirect(url_for("preprocessing.preprocessing_page"))

    preview_path = os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}_{preview_id}_preprocessing.pkl"
    )

    if not os.path.exists(preview_path):
        flash("Preprocessing preview not found.", "error")
        return redirect(url_for("preprocessing.preprocessing_page"))

    processed = load_dataset(preview_path)

    final_path = get_dataset_path()
    save_dataset(processed, final_path)

    os.remove(preview_path)

    session.pop("preprocessing_preview_id", None)

    flash("Preprocessing applied successfully.", "success")

    return redirect(url_for("upload.profile"))
