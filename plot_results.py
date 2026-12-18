
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("behavioral_analysis.csv")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# A. Movement trajectory
axes[0].plot(df["x"], df["y"], color="steelblue",
             linewidth=0.8)

axes[0].scatter(df["x"].iloc[0], df["y"].iloc[0],
                color="green", label="Start")

axes[0].scatter(df["x"].iloc[-1], df["y"].iloc[-1],
                color="red", label="End")

axes[0].set_title("A. Movement trajectory")
axes[0].set_xlabel("X position (px)")
axes[0].set_ylabel("Y position (px)")
axes[0].set_xlim(0, 640)
axes[0].set_ylim(480, 0)
axes[0].set_aspect("equal")
axes[0].legend()

# B. Movement speed
axes[1].plot(df["time"], df["speed"],
             color="steelblue", linewidth=0.7)

axes[1].axhline(
    df["speed"].mean(),
    color="red",
    linestyle="--",
    label="Mean speed"
)

axes[1].set_title("B. Movement speed")
axes[1].set_xlabel("Time (s)")
axes[1].set_ylabel("Speed (px/s)")
axes[1].legend()

plt.tight_layout()

plt.savefig("behavioral_results.png",
            dpi=600, bbox_inches="tight")

plt.show()
