
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


CHART_TYPES = {
    "histogram",
    "bar",
    "pie",
    "box",
    "scatter",
    "line",
    "heatmap"
}


def create_chart(df, chart_type, x_column=None, y_column=None):
    if chart_type not in CHART_TYPES:
        raise ValueError("Unsupported chart type.")

    if chart_type == "heatmap":
        numeric = df.select_dtypes(include="number")

        if numeric.shape[1] < 2:
            raise ValueError(
                "At least two numeric columns are required for a heatmap."
            )

        correlation = numeric.corr()

        figure = px.imshow(
            correlation,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            title="Correlation Heatmap"
        )

        return figure

    if x_column not in df.columns:
        raise ValueError("Please select a valid X-axis column.")

    if chart_type in {"histogram", "box"}:
        if not pd.api.types.is_numeric_dtype(df[x_column]):
            raise ValueError(
                "Select a numeric column for this chart."
            )

    if chart_type == "histogram":
        figure = px.histogram(
            df,
            x=x_column,
            title=f"Distribution of {x_column}",
            template="plotly_white"
        )

    elif chart_type == "bar":
        counts = df[x_column].astype("string").fillna("Missing")
        data = counts.value_counts().head(30).reset_index()
        data.columns = [x_column, "Count"]

        figure = px.bar(
            data,
            x=x_column,
            y="Count",
            title=f"Frequency of {x_column}",
            template="plotly_white"
        )

    elif chart_type == "pie":
        counts = df[x_column].astype("string").fillna("Missing")
        data = counts.value_counts().head(15).reset_index()
        data.columns = [x_column, "Count"]

        figure = px.pie(
            data,
            names=x_column,
            values="Count",
            title=f"Distribution of {x_column}",
            template="plotly_white"
        )

    elif chart_type == "box":
        if y_column:
            if y_column not in df.columns:
                raise ValueError("Invalid grouping column.")

            figure = px.box(
                df,
                x=y_column,
                y=x_column,
                title=f"{x_column} by {y_column}",
                template="plotly_white"
            )
        else:
            figure = px.box(
                df,
                y=x_column,
                title=f"Box Plot of {x_column}",
                template="plotly_white"
            )

    elif chart_type in {"scatter", "line"}:
        if y_column not in df.columns:
            raise ValueError("Please select a valid Y-axis column.")

        if not pd.api.types.is_numeric_dtype(df[y_column]):
            raise ValueError("Y-axis must be numeric.")

        if not pd.api.types.is_numeric_dtype(df[x_column]):
            raise ValueError("X-axis must be numeric.")

        if chart_type == "scatter":
            figure = px.scatter(
                df,
                x=x_column,
                y=y_column,
                title=f"{y_column} vs {x_column}",
                template="plotly_white"
            )
        else:
            figure = px.line(
                df,
                x=x_column,
                y=y_column,
                title=f"{y_column} over {x_column}",
                template="plotly_white"
            )

    figure.update_layout(
        autosize=True,
        margin=dict(l=30, r=30, t=60, b=40)
    )

    return figure
