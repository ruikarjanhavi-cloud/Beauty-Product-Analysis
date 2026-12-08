import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

steps = [
    "Raw Beauty Reviews Dataset",
    "Data Loading & Inspection",
    "Missing Values Handling",
    "Duplicate Removal",
    "Data Standardization",
    "Data Validation",
    "Outlier Detection",
    "Data Normalization",
    "Final Processed Dataset",
    "Data Visualization & Reports"
]

fig, ax = plt.subplots(figsize=(12, 16))

ax.set_xlim(0, 12)
ax.set_ylim(0, 20)
ax.axis("off")

positions = []

for i, step in enumerate(steps):
    y = 18 - i * 1.85

    box = FancyBboxPatch(
        (2, y),
        8,
        1,
        boxstyle="round,pad=0.15",
        linewidth=1.5,
        edgecolor="black",
        facecolor="white"
    )

    ax.add_patch(box)

    ax.text(
        6,
        y + 0.5,
        step,
        ha="center",
        va="center",
        fontsize=12,
        fontweight="bold"
    )

    positions.append(y)

    if i < len(steps) - 1:
        ax.annotate(
            "",
            xy=(6, y - 0.65),
            xytext=(6, y - 0.05),
            arrowprops=dict(
                arrowstyle="->",
                linewidth=1.5
            )
        )

ax.set_title(
    "BEAUTY PRODUCT ANALYSIS\nDATA PREPROCESSING PIPELINE",
    fontsize=17,
    fontweight="bold",
    pad=25
)

plt.tight_layout()

plt.savefig(
    "Week_3/Output/data_preprocessing_flowchart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Flowchart Created Successfully!")
print("Saved: Week_3/Output/data_preprocessing_flowchart.png")