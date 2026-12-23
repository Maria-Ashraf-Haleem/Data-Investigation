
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
from app.services.analyzer import (
    get_dataset_summary,
    get_descriptive_statistics,
    get_frequency_distributions,
    get_group_analysis,
    get_correlation_matrix
)


analysis_bp = Blueprint("analysis", __name__)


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


@analysis_bp.get("/analysis")
def analysis_page():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = [
        column for column in df.columns
        if column not in numeric_columns
    ]

    statistics = get_descriptive_statistics(df)

    frequency_columns = request.args.getlist("frequency_columns")

    if not frequency_columns:
        frequency_columns = categorical_columns[:3]

    frequencies = get_frequency_distributions(
        df,
        frequency_columns
    )

    correlation = get_correlation_matrix(df)

    return render_template(
        "analysis.html",
        summary=get_dataset_summary(df),
        statistics=statistics,
        frequencies=frequencies,
        numeric_columns=numeric_columns,
        categorical_columns=categorical_columns,
        frequency_columns=frequency_columns,
        correlation=correlation.to_html(
            classes="data-table",
            border=0
        ) if correlation is not None else None,
        group_result=None,
        selected_group=None,
        selected_value=None,
        selected_aggregation="mean"
    )


@analysis_bp.post("/analysis/group")
def group_analysis():
    df = get_current_dataset()

    if df is None:
        flash("Please upload a dataset first.", "error")
        return redirect(url_for("main.home"))

    group_column = request.form.get("group_column")
    value_column = request.form.get("value_column")
    aggregation = request.form.get("aggregation")

    try:
        result = get_group_analysis(
            df,
            group_column,
            value_column,
            aggregation
        )

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        return render_template(
            "analysis.html",
            summary=get_dataset_summary(df),
            statistics=get_descriptive_statistics(df),
            frequencies={},
            numeric_columns=numeric_columns,
            categorical_columns=[
                column for column in df.columns
                if column not in numeric_columns
            ],
            frequency_columns=[],
            correlation=None,
            group_result=result.to_html(
                classes="data-table",
                index=False,
                border=0
            ),
            selected_group=group_column,
            selected_value=value_column,
            selected_aggregation=aggregation
        )

    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("analysis.analysis_page"))
