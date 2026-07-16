import pandas as pd
from pathlib import Path


def load_data(path):
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / path

    df = pd.read_csv(file_path)

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"])

    return df