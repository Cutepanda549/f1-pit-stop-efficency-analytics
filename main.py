from src import (
    setup_directories,
    load_race_laps,
    prepare_lap_times,
    get_driver_baselines,
    analyze_pit_stops,
    save_pit_data,
    generate_pit_charts,
)


def main():
    print("=== F1 Pit Stop Efficiency & Track Position Analyzer (2026 Bahrain Grand Prix) ===")
    setup_directories()

    gp_name = input("Enter a 2026 Grand Prix name (or press Enter for Bahrain): ").strip()
    if not gp_name:
        gp_name = "Bahrain"

    print(f"\nLoading 2026 {gp_name} Grand Prix race data...")
    laps = load_race_laps(2026, gp_name)

    print("Calculating driver baselines and green-flag pit stops...")
    laps = prepare_lap_times(laps)
    baselines = get_driver_baselines(laps)
    pit_results = analyze_pit_stops(laps, baselines)

    if pit_results.empty:
        print("No valid green-flag pit stops found for this race.")
        return

    # Save the analyzed pit stop results to .data/
    csv_filename = f"{gp_name.lower().replace(' ', '_')}_2026_pit_analysis.csv"
    save_pit_data(pit_results, csv_filename)

    # Prints a clean summary table by constructor in the terminal
    summary = (
        pit_results.groupby("Team")
        .agg(
            Stops=("TotalPitLoss", "count"),
            MedianPitLoss=("TotalPitLoss", "median"),
            PitLossStdDev=("TotalPitLoss", "std"),
            AvgPositionDelta=("NetPositionDelta", "mean"),
        )
        .sort_values("MedianPitLoss")
        .round(2)
    )

    print(f"\n--- Constructor Pit Stop Summary ({gp_name} 2026) ---")
    print(summary.to_string())

    # Generate and save the two charts into images/
    print("\nGenerating visualizations...")
    generate_pit_charts(pit_results)
    print("\nDone! Check the data/ and images/ folders for your outputs.")


if __name__ == "__main__":
    main()
