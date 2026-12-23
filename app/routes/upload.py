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

from app.services.data_loader import (
    get_file_extension,
    get_excel_sheets,
    load_csv,
    load_excel_sheet,
    save_dataset
)

from app.services.data_profiler import profile_dataset


upload_bp = Blueprint("upload", __name__)


def get_upload_paths(upload_id):
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    processed_folder = current_app.config["PROCESSED_FOLDER"]

    os.makedirs(upload_folder, exist_ok=True)
    os.makedirs(processed_folder, exist_ok=True)

    original_path = None

    for extension in current_app.config["ALLOWED_EXTENSIONS"]:
        candidate = os.path.join(
            upload_folder,
            f"{upload_id}.{extension}"
        )

        if os.path.exists(candidate):
            original_path = candidate
            break

    processed_path = os.path.join(
        processed_folder,
        f"{upload_id}.pkl"
    )

    return original_path, processed_path


def save_and_profile(df, upload_id, filename):
    _, processed_path = get_upload_paths(upload_id)

    save_dataset(df, processed_path)

    session["upload_id"] = upload_id
    session["dataset_name"] = filename

    return redirect(url_for("upload.profile"))


@upload_bp.post("/upload")
def upload_file():
    uploaded_file = request.files.get("file")

    if not uploaded_file or not uploaded_file.filename:
        flash("Please select a file.", "error")
        return redirect(url_for("main.home"))

    extension = get_file_extension(uploaded_file.filename)

    if extension not in current_app.config["ALLOWED_EXTENSIONS"]:
        flash("Only CSV and XLSX files are supported.", "error")
        return redirect(url_for("main.home"))

    upload_id = uuid.uuid4().hex
    safe_filename = f"{upload_id}.{extension}"

    upload_folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_folder, exist_ok=True)

    original_path = os.path.join(upload_folder, safe_filename)
    uploaded_file.save(original_path)

    session["upload_id"] = upload_id
    session["dataset_name"] = uploaded_file.filename

    try:
        if extension == "csv":
            df = load_csv(original_path)

            if df.empty or len(df.columns) == 0:
                raise ValueError("The uploaded file contains no data.")

            return save_and_profile(
                df, upload_id, uploaded_file.filename
            )

        sheets = get_excel_sheets(original_path)

        if not sheets:
            raise ValueError("The Excel file contains no worksheets.")

        if len(sheets) == 1:
            df = load_excel_sheet(original_path, sheets[0])

            if df.empty or len(df.columns) == 0:
                raise ValueError("The selected sheet contains no data.")

            return save_and_profile(
                df, upload_id, uploaded_file.filename
            )

        return render_template(
            "sheet_selection.html",
            sheets=sheets,
            filename=uploaded_file.filename
        )

    except Exception as error:
        session.pop("upload_id", None)
        session.pop("dataset_name", None)

        if os.path.exists(original_path):
            os.remove(original_path)

        flash(f"Unable to read the file: {error}", "error")
        return redirect(url_for("main.home"))


@upload_bp.post("/select-sheet")
def select_sheet():
    upload_id = session.get("upload_id")

    if not upload_id:
        flash("Please upload a file first.", "error")
        return redirect(url_for("main.home"))

    original_path, _ = get_upload_paths(upload_id)

    if not original_path or not original_path.endswith(".xlsx"):
        flash("The Excel file could not be found.", "error")
        return redirect(url_for("main.home"))

    sheet_name = request.form.get("sheet_name")

    try:
        sheets = get_excel_sheets(original_path)

        if sheet_name not in sheets:
            raise ValueError("Invalid worksheet selection.")

        df = load_excel_sheet(original_path, sheet_name)

        if df.empty or len(df.columns) == 0:
            raise ValueError("The selected sheet contains no data.")

        return save_and_profile(
            df,
            upload_id,
            session.get("dataset_name", "Dataset")
        )

    except Exception as error:
        flash(f"Unable to load the selected sheet: {error}", "error")
        return redirect(url_for("main.home"))


@upload_bp.get("/profile")
def profile():
    upload_id = session.get("upload_id")

    if not upload_id:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    _, processed_path = get_upload_paths(upload_id)

    if not os.path.exists(processed_path):
        flash("Dataset not found. Please upload it again.", "error")
        return redirect(url_for("main.home"))

    from app.services.data_loader import load_dataset

    df = load_dataset(processed_path)
    report = profile_dataset(df)

    return render_template(
        "profile.html",
        report=report,
        dataset_name=session.get("dataset_name", "Dataset")
    )