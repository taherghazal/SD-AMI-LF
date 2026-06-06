import pandas as pd


def resample_and_clean(df: pd.DataFrame, freq: str = '6S') -> pd.DataFrame:
    out = df.copy()
    out = out.sort_index()
    out = out.resample(freq).mean().interpolate(limit_direction='both')
    return out


def normalize_series(df: pd.DataFrame) -> pd.DataFrame:
    return (df - df.mean()) / (df.std() + 1e-8)


def anomaly_screen(df: pd.DataFrame, z: float = 3.0) -> pd.DataFrame:
    s = (df - df.rolling(30, min_periods=5).mean()) / (df.rolling(30, min_periods=5).std() + 1e-8)
    return df.mask(s.abs() > z).interpolate(limit_direction='both')
