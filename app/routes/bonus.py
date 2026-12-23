
import os
import uuid
from io import BytesIO

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
    send_file
)

from app.services.data_loader import load_dataset, save_dataset
from app.services.data_quality import generate_quality_report
from app.services.type_detector import (
    detect_column_types,
    apply_detected_types
)
from app.services.data_filter import filter_dataset


bonus_bp = Blueprint("bonus", __name__)


def get_dataset_path():
    upload_id = session.get("upload_id")

    if not upload_id:
        return None

    return os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}.pkl"
    )


def get_current_dataset():
    path = get_dataset_path()

    if not path or not os.path.exists(path):
        return None

    return load_dataset(path)


@bonus_bp.get("/quality-report")
def quality_report():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    report = generate_quality_report(df)

    return render_template(
        "quality_report.html",
        report=report,
        dataset_name=session.get("dataset_name", "Dataset")
    )


@bonus_bp.route("/type-detection", methods=["GET", "POST"])
def type_detection():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    if request.method == "POST":
        selected_columns = request.form.getlist("apply_columns")

        selected_types = {
            column: request.form.get(f"type_{column}")
            for column in selected_columns
        }

        try:
            converted = apply_detected_types(
                df,
                selected_types
            )

            preview_id = uuid.uuid4().hex

            preview_path = os.path.join(
                current_app.config["PROCESSED_FOLDER"],
                f"{session['upload_id']}_{preview_id}_types.pkl"
            )

            save_dataset(converted, preview_path)

            session["type_preview_id"] = preview_id

            return render_template(
                "type_detection.html",
                results=detect_column_types(df),
                preview=converted.head(10).to_html(
                    classes="data-table",
                    index=False,
                    border=0
                ),
                preview_ready=True
            )

        except ValueError as error:
            flash(str(error), "error")

    return render_template(
        "type_detection.html",
        results=detect_column_types(df),
        preview=None,
        preview_ready=False
    )


@bonus_bp.post("/type-detection/apply")
def apply_type_detection():
    upload_id = session.get("upload_id")
    preview_id = session.get("type_preview_id")

    if not upload_id or not preview_id:
        flash("Please generate a type conversion preview first.", "error")
        return redirect(url_for("bonus.type_detection"))

    preview_path = os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}_{preview_id}_types.pkl"
    )

    if not os.path.exists(preview_path):
        flash("Type conversion preview not found.", "error")
        return redirect(url_for("bonus.type_detection"))

    converted = load_dataset(preview_path)

    save_dataset(converted, get_dataset_path())

    os.remove(preview_path)
    session.pop("type_preview_id", None)

    flash("Data types updated successfully.", "success")

    return redirect(url_for("main.explorer"))


@bonus_bp.get("/filter")
def filter_page():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    return render_template(
        "data_filter.html",
        columns=df.columns.tolist(),
        rows=len(df),
        result=None
    )


@bonus_bp.post("/filter")
def apply_filters():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    columns = request.form.getlist("filter_columns")
    operators = request.form.getlist("operators")
    values = request.form.getlist("values")
    second_values = request.form.getlist("second_values")

    if not columns or not (
        len(columns) == len(operators) == len(values) == len(second_values)
    ):
        flash("Invalid filter configuration.", "error")
        return redirect(url_for("bonus.filter_page"))

    filtered = df.copy()

    try:
        for column, operator, value, second_value in zip(
            columns, operators, values, second_values
        ):
            filtered = filter_dataset(
                filtered,
                column,
                operator,
                value,
                second_value
            )

        preview_id = uuid.uuid4().hex

        preview_path = os.path.join(
            current_app.config["PROCESSED_FOLDER"],
            f"{session['upload_id']}_{preview_id}_filter.pkl"
        )

        save_dataset(filtered, preview_path)

        old_preview_id = session.get("filter_preview_id")

        if old_preview_id:
            old_path = os.path.join(
                current_app.config["PROCESSED_FOLDER"],
                f"{session['upload_id']}_{old_preview_id}_filter.pkl"
            )

            if os.path.exists(old_path):
                os.remove(old_path)

        session["filter_preview_id"] = preview_id

        return render_template(
            "data_filter.html",
            columns=df.columns.tolist(),
            rows=len(df),
            result=filtered.head(20).to_html(
                classes="data-table",
                index=False,
                border=0
            ),
            original_rows=len(df),
            filtered_rows=len(filtered),
            filters_count=len(columns)
        )

    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("bonus.filter_page"))


@bonus_bp.get("/filter/export")
def export_filtered():
    upload_id = session.get("upload_id")
    preview_id = session.get("filter_preview_id")

    if not upload_id or not preview_id:
        flash("Generate a filtered dataset first.", "error")
        return redirect(url_for("bonus.filter_page"))

    preview_path = os.path.join(
        current_app.config["PROCESSED_FOLDER"],
        f"{upload_id}_{preview_id}_filter.pkl"
    )

    if not os.path.exists(preview_path):
        flash("Filtered dataset not found.", "error")
        return redirect(url_for("bonus.filter_page"))

    filtered = load_dataset(preview_path)

    output = BytesIO()
    output.write(filtered.to_csv(index=False).encode("utf-8-sig"))
    output.seek(0)

    return send_file(
        output,
        mimetype="text/csv",
        as_attachment=True,
        download_name="filtered_dataset.csv"
    )


@bonus_bp.post("/filter/reset")
def reset_filters():
    preview_id = session.pop("filter_preview_id", None)
    upload_id = session.get("upload_id")

    if preview_id and upload_id:
        preview_path = os.path.join(
            current_app.config["PROCESSED_FOLDER"],
            f"{upload_id}_{preview_id}_filter.pkl"
        )

        if os.path.exists(preview_path):
            os.remove(preview_path)

    return redirect(url_for("bonus.filter_page"))
