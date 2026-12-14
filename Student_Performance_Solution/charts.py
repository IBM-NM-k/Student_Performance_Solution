"""charts.py - Part 7: Matplotlib dashboard (2x3) and the outlier box plots."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from loader import SUBJECTS


def outlier_boxplots(raw, path="outlier_boxplots.png"):
    """Box plots of the RAW data to show the outliers found by the IQR rule."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].boxplot(raw["Study_Hours_Per_Week"].dropna(), vert=False)
    axes[0].set_title("Study hours/week (raw)")
    axes[1].boxplot(raw["Statistics"].dropna(), vert=False)
    axes[1].set_title("Statistics marks (raw)")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def dashboard(df, path="dashboard.png"):
    fig, ax = plt.subplots(2, 3, figsize=(18, 10))
    fig.suptitle("Student Performance Dashboard", fontsize=18, fontweight="bold")

    # 1. Bar - average by department
    dept = df.groupby("Department")["Average"].mean().sort_values(ascending=False)
    bars = ax[0, 0].bar(dept.index, dept.values, color="#4C78A8")
    ax[0, 0].bar_label(bars, fmt="%.1f")
    ax[0, 0].set_title("Average Marks by Department")
    ax[0, 0].set_ylabel("Average marks")
    ax[0, 0].set_ylim(0, max(dept.values) + 10)

    # 2. Histogram - Average
    ax[0, 1].hist(df["Average"], bins=20, color="#59A14F", edgecolor="white")
    ax[0, 1].axvline(df["Average"].mean(), color="red", linestyle="--", label="Mean")
    ax[0, 1].set_title("Distribution of Average Marks")
    ax[0, 1].set_xlabel("Average")
    ax[0, 1].set_ylabel("Students")
    ax[0, 1].legend()

    # 3. Scatter - study hours vs average
    ax[0, 2].scatter(df["Study_Hours_Per_Week"], df["Average"], alpha=0.5, color="#F28E2B", s=18)
    ax[0, 2].set_title("Study Hours vs Average")
    ax[0, 2].set_xlabel("Study hours per week")
    ax[0, 2].set_ylabel("Average")

    # 4. Box - marks by subject
    ax[1, 0].boxplot([df[s] for s in SUBJECTS], tick_labels=SUBJECTS)
    ax[1, 0].set_title("Marks by Subject")
    ax[1, 0].set_ylabel("Marks")

    # 5. Pie - grades
    order = [g for g in ["A+", "A", "B", "C", "D", "F"] if g in set(df["Grade"])]
    counts = df["Grade"].value_counts().reindex(order)
    pct = counts / counts.sum() * 100
    ax[1, 1].pie(counts, startangle=90, wedgeprops={"edgecolor": "white"},
                 autopct=lambda p: f"{p:.1f}%" if p >= 5 else "", pctdistance=0.75)
    ax[1, 1].legend([f"{g}: {c} ({p:.1f}%)" for g, c, p in zip(counts.index, counts, pct)],
                    loc="center left", bbox_to_anchor=(0.95, 0.5), fontsize=9)
    ax[1, 1].set_title("Grade Distribution")

    # 6. Line - average by exam date
    daily = df.groupby("Exam_Date")["Average"].mean()
    ax[1, 2].plot(daily.index, daily.values, marker="o", color="#E15759")
    ax[1, 2].set_title("Average Marks by Exam Date")
    ax[1, 2].set_ylabel("Average")
    ax[1, 2].tick_params(axis="x", rotation=45)

    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(path, dpi=130)
    plt.close(fig)
