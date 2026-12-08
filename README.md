# F1 Pit Stop Efficiency & Track Position Impact (2026 Bahrain Grand Prix)

An end-to-end Python data analysis pipeline examining how Formula 1 pit crew execution and pit-lane time loss translate into net track position gained or lost during green-flag race cycles.

## The Racing Problem
In modern Formula 1, on-track overtaking is heavily constrained by dirty air and track layout, making pit road one of the highest-leverage environments for gaining track position. However, raw stationary tire-change times only tell part of the story. This project quantifies **total pit-lane time loss** (entry, stationary service, and exit) across constructors and evaluates how consistency in pit execution directly impacts a race's outcome and undercut success.

## How to Run
1. **Clone the Repository:** `git clone https://github.com/Cutepanda549/f1-pit-stop-efficency-analytics.git && cd f1-pit-stop-efficency-analytics`
2. **Install Dependencies:** `pip install -r requirements.txt`
3. **Run Main File:** `python main.py`

## Results & Key Findings - 2026 Bahrain Grand Prix
Analyzing 27 valid green-flag pit stops across all 11 constructors at the 2026 Bahrain Grand Prix revealed clear differences between pit-lane speed, stop consistency, and immediate track-position impact:

## Constructor Pit Stop Summary (Bahrain 2026)
| Constructor | Green-Flag Stops | Median Pit Loss (s) | Pit Loss Std Dev (s)| Avg Net Position Delta (+/- 2 Laps) |
| --- | --- | --- | --- | --- |
| **McLaren** | 2 | 24.28 | 1.28 | -1.50 |
| **Aston Martin** | 2 | 24.83 | 1.03 | -1.50 |
| **Racing Bulls** | 2 | 26.18 | 1.38 | -2.50 |
| **Alpine** | 3 | 26.34 | 0.59 | -4.00 |
| **Mercedes** | 2 | 26.61 | 1.66 | 0.00 |
| **Williams** | 2 | 27.19 | 1.50 | -5.00 |
| **Haas F1 Team** | 4 | 27.42 | 6.97 | -3.00 |
| **Ferrari** | 3 | 27.63 | 37.02 | -6.00 |
| **Red Bull Racing** | 2 | 28.09 | 0.74 | -0.50 |
| **Cadillac** | 3 | 28.47 | 1.95 | -2.33 |
| **Audi** | 2 | 38.20 | 18.55 | -4.00 |

### Key Takeaways
- **<ins>Pit-Stop Frequency Distribution</ins>:** *Haas F1 Team* recorded the highest number of green-flag pit stops (**4**). Three constructors logged **3 stops** (*Alpine*, *Ferrari*, and *Cadillac*), while the remaining seven constructors logged **2 stops** (*McLaren*, *Aston Martin*, *Racing Bulls*, *Mercedes*, *Williams*, *Red Bull Racing*, and *Audi*).<br>
- **<ins>Fastest Median Pit-Lane Execution</ins>:** *McLaren* (`24.28s`) and *Aston Martin* (`24.83s`) achieved the lowest median total pit-lane time loss, outperforming the field median by nearly 2.5 to 3 seconds per stop.<br>
- **<ins>Outlier Pit Loss & Variance</ins>:** Although *Audi* only completed 2 green-flag stops, they recorded the highest median pit-lane loss (`38.20s`). At the same time, *Ferrari* had the largest pit-loss standard deviation (`37.02s`), suggesting a major slow stop or pit-lane delay skewed consistency.<br>
- **<ins>Track Position Preservation</ins>:** *Mercedes* (`0.00`) and *Red Bull Racing* (`-0.50`) best preserved track position within the +/- 2-lap window around their stops, whereas *Ferrari* experienced the steepest average net position drop (`-6.00` places).<br>

### Visualizations 
![Constructor Time Loss Distribution](images/pit_loss_boxplot.png)
![Pit Loss vs. Net Track Position Delta](images/position_delta_scatter.png)

## Future Work 
- **<ins>Multi-Race Season Aggregation</ins>:** Expand the single-race Command-Line Interface (CLI) workflow to analyze all 2026 Grands Prix by normalizing pit-lane time loss against circuit-specific pit-lane length and speed limits, enabling accurate cross-track constructor comparisons.<br>
- **<ins>Safety Car & Virtual Safety Car Pit Stop Modeling</ins>:** Separate neutralizations (Virtual Safety Car & full Safety Car laps) from green-flag baselines rather than filtering them out, quantifying how much pit-lane time loss shrinks during caution periods.
