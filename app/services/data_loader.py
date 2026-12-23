import os
import pickle
import pandas as pd


def get_file_extension(filename):
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def load_csv(file_path):
    try:
        return pd.read_csv(
            file_path,
            sep=None,
            engine="python",
            encoding="utf-8-sig"
        )
    except UnicodeDecodeError:
        return pd.read_csv(
            file_path,
            sep=None,
            engine="python",
            encoding="latin-1"
        )


def get_excel_sheets(file_path):
    with pd.ExcelFile(file_path) as workbook:
        return workbook.sheet_names


def load_excel_sheet(file_path, sheet_name):
    return pd.read_excel(
        file_path,
        sheet_name=sheet_name
    )


def save_dataset(dataframe, file_path):
    with open(file_path, "wb") as file:
        pickle.dump(dataframe, file)


def load_dataset(file_path):
    with open(file_path, "rb") as file:
        return pickle.load(file)