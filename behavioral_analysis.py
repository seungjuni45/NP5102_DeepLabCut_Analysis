import pandas as pd
import numpy as np

df = pd.read_csv("mouse_center.csv")

fps = 30
threshold = 0.6

# Low-likelihood filtering
df.loc[df["likelihood"] < threshold, ["x", "y"]] = np.nan

# Time
df["time"] = np.arange(len(df)) / fps

# Movement distance
df["dx"] = df["x"].diff()
df["dy"] = df["y"].diff()

df["distance"] = np.sqrt(df["dx"]**2 + df["dy"]**2)

# Movement speed
df["speed"] = df["distance"] * fps

# Results
print(f"Total distance: {df['distance'].sum():.2f} px")
print(f"Mean speed: {df['speed'].mean():.2f} px/s")
print(f"Maximum speed: {df['speed'].max():.2f} px/s")

# Save results
df.to_csv("behavioral_analysis.csv", index=False)