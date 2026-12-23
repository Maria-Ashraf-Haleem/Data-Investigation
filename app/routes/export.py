
import os
import re
from io import BytesIO

import pandas as pd

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    send_file,
    session,
    url_for
)

from app.services.data_loader import load_dataset
from app.services.report_generator import generate_pdf_report


export_bp = Blueprint("export", __name__)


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


def get_safe_filename():
    name = session.get("dataset_name", "dataset")
    name = os.path.splitext(name)[0]
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", name)


@export_bp.get("/export")
def export_page():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    upload_id = session.get("upload_id")

    chart_path = os.path.join(
        current_app.config["EXPORT_FOLDER"],
        f"{upload_id}_latest_chart.html"
    )

    return render_template(
        "export.html",
        dataset_name=session.get("dataset_name", "Dataset"),
        rows=len(df),
        columns=len(df.columns),
        chart_available=os.path.exists(chart_path)
    )


@export_bp.get("/export/csv")
def export_csv():
    df = get_current_dataset()

    if df is None:
        flash("Dataset not found.", "error")
        return redirect(url_for("main.home"))

    output = BytesIO()
    output.write(df.to_csv(index=False).encode("utf-8-sig"))
    output.seek(0)

    return send_file(
        output,
        mimetype="text/csv",
        as_attachment=True,
        download_name=f"{get_safe_filename()}_processed.csv"
    )


@export_bp.get("/export/excel")
def export_excel():
    df = get_current_dataset()

    if df is None:
        flash("Dataset not found.", "error")
        return redirect(url_for("main.home"))

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name="Processed Data",
            index=False
        )

        df.dtypes.astype(str).to_frame(
            "Data Type"
        ).to_excel(
            writer,
            sheet_name="Column Information"
        )

    output.seek(0)

    return send_file(
        output,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=f"{get_safe_filename()}_processed.xlsx"
    )


@export_bp.get("/export/pdf")
def export_pdf():
    df = get_current_dataset()

    if df is None:
        flash("Dataset not found.", "error")
        return redirect(url_for("main.home"))

    output = generate_pdf_report(
        df,
        session.get("dataset_name", "Dataset")
    )

    return send_file(
        output,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"{get_safe_filename()}_report.pdf"
    )


@export_bp.get("/export/chart")
def export_chart():
    upload_id = session.get("upload_id")

    if not upload_id:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    chart_path = os.path.join(
        current_app.config["EXPORT_FOLDER"],
        f"{upload_id}_latest_chart.html"
    )

    if not os.path.exists(chart_path):
        flash("Generate a chart before downloading it.", "error")
        return redirect(url_for("visualization.visualization_page"))

    return send_file(
        chart_path,
        mimetype="text/html",
        as_attachment=True,
        download_name=f"{get_safe_filename()}_visualization.html"
    )
