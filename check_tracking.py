import cv2
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("mouse_center.csv")
video = next(Path(".").glob("*labeled*.mp4"))

cap = cv2.VideoCapture(str(video))

# Likelihood가 가장 낮은 5개 프레임
lowest = df.nsmallest(5, "likelihood")

fig, axes = plt.subplots(1, 5, figsize=(15, 4))

for ax, (frame, row) in zip(axes, lowest.iterrows()):
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame)
    ret, img = cap.read()

    if ret:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        ax.imshow(img)

        # Mouse center 위치를 빨간 원으로 표시
        ax.scatter(
            row["x"], row["y"],
            s=150, facecolors="none",
            edgecolors="red", linewidths=2
        )

        ax.set_title(
            f"Frame {frame}\n"
            f"Likelihood: {row['likelihood']:.3f}"
        )
        ax.axis("off")

cap.release()
plt.tight_layout()
plt.show()