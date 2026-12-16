import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

project_dir = Path(__file__).resolve().parents[1]
csv_path = project_dir / "data" / "student-mat.csv"
df = pd.read_csv(csv_path, sep=";")

# Map numeric codes to readable labels
study_labels = {1: "< 2 hrs", 2: "2–5 hrs", 3: "5–10 hrs", 4: "> 10 hrs"}
df["study_label"] = df["studytime"].map(study_labels)
order = ["< 2 hrs", "2–5 hrs", "5–10 hrs", "> 10 hrs"]

plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

# 1. Boxplot shows median and interquartile range (IQR)
ax = sns.boxplot(
    data=df, x="study_label", y="G3", order=order,
    width=0.45, palette="Blues", fliersize=0
)

# 2. Stripplot overlays every individual student
sns.stripplot(
    data=df, x="study_label", y="G3", order=order,
    color="#1f2937", alpha=0.45, jitter=0.18, size=5
)

# 3. Annotate sample size (n) and mean above each group
stats = df.groupby("study_label")["G3"].agg(["count", "mean"]).reindex(order)
for i, (label, row) in enumerate(stats.iterrows()):
    ax.text(
        i, 21.2, f"n = {int(row['count'])}\nMean: {row['mean']:.1f}",
        ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#374151"
    )

plt.ylim(-1, 23.5)
plt.title("Final Math Grade (G3) Distribution by Weekly Study Time", fontsize=14, fontweight="bold", pad=20)
plt.xlabel("Weekly Study Time", fontsize=11)
plt.ylabel("Final Grade (0–20 Scale)", fontsize=11)
sns.despine(left=True)
plt.tight_layout()
plt.show()
