import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("matplotlib/batsman_season_record.csv")

# Create positions for batsmen
x = np.arange(df.shape[0])

# Three years
plt.bar(x - 0.2, df['2015'], width=0.2, color='yellow', label='2015')
plt.bar(x,       df['2016'], width=0.2, color='red',    label='2016')
plt.bar(x + 0.2, df['2017'], width=0.2, color='blue',   label='2017')

# Replace numerical positions with names
plt.xticks(x, df['batsman'])

plt.legend()
plt.show()
