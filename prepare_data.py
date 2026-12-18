import pandas as pd
from pathlib import Path

df = pd.read_hdf(next(Path(".").glob("*.h5")))
df.to_csv("tracking_coordinates.csv")

center = df.xs("mouse_center", level="bodyparts", axis=1)
center.columns = center.columns.get_level_values("coords")
center.to_csv("mouse_center.csv")

print(center["likelihood"].describe())
print("Frames below 0.6:", (center["likelihood"] < 0.6).sum())
