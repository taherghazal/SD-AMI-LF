import pandas as pd


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out['hour'] = out.index.hour
    out['dayofweek'] = out.index.dayofweek
    out['minute'] = out.index.minute
    return out


def add_lag_features(df: pd.DataFrame, target: str, lags=(1, 5, 10, 30)) -> pd.DataFrame:
    out = df.copy()
    for lag in lags:
        out[f'{target}_lag_{lag}'] = out[target].shift(lag)
    out[f'{target}_roll_mean_30'] = out[target].rolling(30).mean()
    out[f'{target}_roll_std_30'] = out[target].rolling(30).std()
    return out.dropna()
