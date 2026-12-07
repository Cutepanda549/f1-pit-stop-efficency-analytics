import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Converts Lap Time of Timedeltas to float seconds for numerical analysis
def prepare_lap_times(laps: pd.DataFrame) -> pd.DataFrame:
    df = laps.copy()
    df["LapTimeSeconds"] = df["LapTime"].dt.total_seconds()
    return df
  
# Calculates each driver's median clean green-flag lap time (seconds)
def get_driver_baselines(df: pd.DataFrame) -> pd.Series:
    clean_laps = df[
        df["PitInTime"].isna() &
        df["PitOutTime"].isna() &
        (df["TrackStatus"] == "1") &
        df["LapTimeSeconds"].notna()
    ]
    return clean_laps.groupby("Driver")["LapTimeSeconds"].median()
