import os
import pandas as pd
import fastf1

#Creates a local cache and data folders (if they don't already exist)
def setup_directories():
    os.makedirs("cache", exist_ok=True)
    os.makedirs("data", exist_ok=True)
    fastf1.Cache.enable_cache("cache")

#Loads official race session laps for a given year and Grand Prix 
def load_race_laps(year: int, grand_prix: str) -> pd.DataFrame:
    session = fastf1.get_session(year, grand_prix, "R")
    session.load(telemetry=False, weather=False, messages=False)
    return session.laps

#Filters race laps to isolate green-flag pit-in and pit-out laps
def filter_green_flag_pits(laps: pd.DataFrame) -> pd.DataFrame
    is_pit_lap = laps["PitInTime"].notna() | laps["PitOutTime"],notna()
    is_green_flag = laps["TrackStatus"] == "1"

    green_pit_laps = laps[is_pit_laps & is_green_flag].copy()
    return green_pit_laps
