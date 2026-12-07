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

#
def 
