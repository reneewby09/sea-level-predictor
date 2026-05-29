import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit using all data
    all_regression = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    year_extended = np.arange(df['Year'].min(), 2051)
    plt.plot(year_extended,
             all_regression.intercept + all_regression.slope * year_extended,
             'r')

    # Create second line of best fit using data from year 2000 onward
    recent_df = df[df['Year'] >= 2000]
    recent_regression = linregress(recent_df['Year'], recent_df['CSIRO Adjusted Sea Level'])
    year_recent = np.arange(recent_df['Year'].min(), 2051)
    plt.plot(year_recent,
             recent_regression.intercept + recent_regression.slope * year_recent,
             'g')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.xticks(np.arange(1850, 2076, 25))
    plt.xlim(1850, 2075)

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()