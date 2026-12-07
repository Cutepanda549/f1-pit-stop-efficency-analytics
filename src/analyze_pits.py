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
    
# Calculates total pit-lane time loss and net position change for each green-flag stop
def analyze_pit_stops(df: pd.DataFrame, baselines: pd.Series) -> pd.DataFrame:
    pit_records = []

    for driver, driver_laps in df.groupby("Driver"):
        driver_laps = driver_laps.sort_values("LapNumber").set_index("LapNumber")
        baseline_pace = baselines.get(driver)

        if pd.isna(baseline_pace):
            continue

        # Finds laps where the driver entered the pits under green-flag conditions
        pit_in_laps = driver_laps[
            driver_laps["PitInTime"].notna() & (driver_laps["TrackStatus"] == "1")
        ]

        for lap_num, in_row in pit_in_laps.iterrows():
            # Ensure the out-lap (lap_num + 1) and +/- 2 position laps exist
            if (lap_num + 1) not in driver_laps.index:
                continue
            if (lap_num - 2) not in driver_laps.index or (lap_num + 2) not in driver_laps.index:
                continue

            out_row = driver_laps.loc[lap_num + 1]
            in_lap_time = in_row["LapTimeSeconds"]
            out_lap_time = out_row["LapTimeSeconds"]

            # Skip if either lap time is missing
            if pd.isna(in_lap_time) or pd.isna(out_lap_time):
                continue

            pos_before = driver_laps.loc[lap_num - 2, "Position"]
            pos_after = driver_laps.loc[lap_num + 2, "Position"]

            total_pit_loss = (in_lap_time + out_lap_time) - (2 * baseline_pace)
            net_position_delta = pos_before - pos_after

            pit_records.append({
                "Driver": driver,
                "Team": in_row["Team"],
                "PitInLap": int(lap_num),
                "TotalPitLoss": round(total_pit_loss, 3),
                "NetPositionDelta": int(net_position_delta),
            })

    return pd.DataFrame(pit_records)

# Generates & saves charts (Box plot + Scatter plot) 
def generate_pit_charts(pit_df: pd.DataFrame, output_dir: str = "images") -> None:
    if pit_df.empty:
        print("No valid green-flag pit stops found to plot.")
        return

    os.makedirs(output_dir, exist_ok=True)

    # Box plot -> Constructor pit-lane time loss
    team_order = pit_df.groupby("Team")["TotalPitLoss"].median().sort_values().index

    plt.figure(figsize=(10, 6))
    sns.boxplot(data=pit_df, x="TotalPitLoss", y="Team", order=team_order)
    plt.title("Constructor Green-Flag Pit-Lane Time Loss")
    plt.xlabel("Total Pit-Lane Time Loss (seconds)")
    plt.ylabel("Constructor")
    plt.savefig(os.path.join(output_dir, "pit_loss_boxplot.png"), bbox_inches="tight")
    plt.close()

    # Scatter plot -> Pit loss vs. net track position gained/lost
    plt.figure(figsize=(9, 6))
    sns.regplot(data=pit_df, x="TotalPitLoss", y="NetPositionDelta")
    plt.axhline(0, color="gray", linestyle="--")
    plt.title("Total Pit-Lane Loss vs. Net Track Position Delta")
    plt.xlabel("Total Pit-Lane Time Loss (seconds)")
    plt.ylabel("Net Position Delta (+ = Gained, - = Lost)")
    plt.savefig(os.path.join(output_dir, "position_delta_scatter.png"), bbox_inches="tight")
    plt.close()

    print("Saved charts")
