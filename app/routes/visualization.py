
import os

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

from app.services.data_loader import load_dataset
from app.services.visualizer import create_chart


visualization_bp = Blueprint("visualization", __name__)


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


@visualization_bp.route("/visualization", methods=["GET", "POST"])
def visualization_page():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    columns = df.columns.tolist()

    chart_html = None
    selected_chart = "histogram"
    selected_x = ""
    selected_y = ""

    if request.method == "POST":
        selected_chart = request.form.get("chart_type", "")
        selected_x = request.form.get("x_column", "")
        selected_y = request.form.get("y_column", "")

        try:
            figure = create_chart(
                df,
                selected_chart,
                selected_x or None,
                selected_y or None
            )

            chart_html = figure.to_html(
                full_html=False,
                include_plotlyjs="cdn",
                config={"responsive": True}
            )

            upload_id = session.get("upload_id")
            export_folder = current_app.config["EXPORT_FOLDER"]

            os.makedirs(export_folder, exist_ok=True)

            chart_path = os.path.join(
                export_folder,
                f"{upload_id}_latest_chart.html"
            )

            figure.write_html(
                chart_path,
                include_plotlyjs="cdn",
                config={"responsive": True}
            )

        except ValueError as error:
            flash(str(error), "error")

    return render_template(
        "visualization.html",
        columns=columns,
        numeric_columns=numeric_columns,
        chart_html=chart_html,
        selected_chart=selected_chart,
        selected_x=selected_x,
        selected_y=selected_y
    )
