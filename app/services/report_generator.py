
from io import BytesIO
from math import isfinite
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from app.services.analyzer import (
    get_dataset_summary,
    get_descriptive_statistics
)


def format_value(value):
    if value is None:
        return "-"

    try:
        number = float(value)

        if not isfinite(number):
            return "-"

        return f"{number:.3f}"

    except (TypeError, ValueError):
        return escape(str(value))


def generate_pdf_report(df, dataset_name):
    output = BytesIO()

    document = SimpleDocTemplate(
        output,
        pagesize=landscape(A4),
        rightMargin=0.4 * inch,
        leftMargin=0.4 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#183153")
    )

    elements = [
        Paragraph("Data Investigation Report", title_style),
        Spacer(1, 12),
        Paragraph(
            f"Dataset: {escape(str(dataset_name))}",
            styles["Heading2"]
        ),
        Spacer(1, 12)
    ]

    summary = get_dataset_summary(df)

    summary_data = [
        ["Metric", "Value"],
        ["Rows", summary["rows"]],
        ["Columns", summary["columns"]],
        ["Numeric Columns", summary["numeric_count"]],
        ["Categorical Columns", summary["categorical_count"]],
        ["Missing Values", summary["missing"]],
        ["Duplicate Rows", summary["duplicates"]],
        ["Memory Usage (MB)", summary["memory_mb"]]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[2.5 * inch, 1.5 * inch]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#F1F4F8")
        ])
    ]))

    elements.extend([
        Paragraph("Dataset Overview", styles["Heading2"]),
        summary_table,
        Spacer(1, 18),
        Paragraph("Column Information", styles["Heading2"])
    ])

    column_data = [
        ["Column", "Data Type", "Non-Null", "Missing", "Unique"]
    ]

    for column in df.columns:
        column_data.append([
            str(column)[:35],
            str(df[column].dtype),
            str(df[column].count()),
            str(df[column].isna().sum()),
            str(df[column].nunique())
        ])

    column_table = Table(
        column_data,
        repeatRows=1,
        colWidths=[
            2.5 * inch,
            1.4 * inch,
            1.2 * inch,
            1.2 * inch,
            1.2 * inch
        ]
    )

    column_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("PADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#F1F4F8")
        ])
    ]))

    elements.extend([
        column_table,
        Spacer(1, 18)
    ])

    statistics = get_descriptive_statistics(df)

    if statistics is not None:
        elements.append(
            Paragraph("Numerical Statistics", styles["Heading2"])
        )

        headers = ["Column"] + [
            str(value) for value in statistics.columns
        ]

        stats_data = [headers]

        for column, row in statistics.iterrows():
            values = [
                str(column)[:25]
            ] + [
                format_value(value)
                for value in row
            ]

            stats_data.append(values)

        stats_table = Table(
            stats_data,
            repeatRows=1
        )

        stats_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("PADDING", (0, 0), (-1, -1), 4),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
                colors.white,
                colors.HexColor("#F1F4F8")
            ])
        ]))

        elements.append(stats_table)

    document.build(elements)

    output.seek(0)

    return output
