from pathlib import Path
import pandas as pd


def load_house_csv(path: str | Path, ts_col: str = 'timestamp', value_col: str = 'power') -> pd.DataFrame:
    df = pd.read_csv(path)
    df[ts_col] = pd.to_datetime(df[ts_col])
    df = df.set_index(ts_col).sort_index()
    return df[[value_col]].rename(columns={value_col: 'load'})
