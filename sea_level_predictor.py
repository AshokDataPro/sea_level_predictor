import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots()

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # Linear regression using all data
    slope, intercept, r_value, p_value, std_err = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # Create x values through 2050
    years = pd.Series(range(1880, 2051))

    # Calculate predicted sea levels
    sea_level = slope * years + intercept

    # Plot first line of best fit
    ax.plot(
        years,
        sea_level
    )

    # Filter data from year 2000 onward
    df_recent = df[df["Year"] >= 2000]

    # Linear regression using data from 2000 onward
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"]
    )

    # Create years from 2000 through 2050
    recent_years = pd.Series(range(2000, 2051))

    # Calculate predicted sea levels
    recent_sea_level = (
        slope_recent * recent_years +
        intercept_recent
    )

    # Plot second line of best fit
    ax.plot(
        recent_years,
        recent_sea_level
    )

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save and return figure
    fig.savefig("sea_level_plot.png")
    return fig
