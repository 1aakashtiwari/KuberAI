import pandas as pd


def load_data(path):
    df = pd.read_csv(path)

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"])

    return df