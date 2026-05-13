# Install required libraries
# Run this in terminal if libraries are missing:
# pip install pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Dataset path
dataset_path = r"C:\Users\lenovo\OneDrive\Desktop\Activity7_Daata_Visualization\spotify dataset\spotify_top_1000_tracks.csv"

# Load dataset
df = pd.read_csv(dataset_path, encoding='utf-8')

# Show first 5 rows
print(df.head())