44
"""main.py - runs Parts 3-7 end to end and creates all deliverables."""
import pandas as pd
import loader, analysis, charts, numpy_part
from loader import SUBJECTS

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)


def title(t):
    print("\n" + "=" * 70 + f"\n{t}\n" + "=" * 70)


def main():
    raw = loader.load_csv("student_performance.csv")
    dept = loader.load_csv("department_info.csv")
    if raw is None or dept is None:
        return

    title("PART 5 - First look (raw data)")
    print(raw.head()); print(raw.tail())
    raw.info()
    print(raw.describe().round(2))

    title("PART 6 - Shape, dtypes, unique counts (raw)")
    print("Shape:", raw.shape)
    print(raw.dtypes)
    print(raw.nunique())
    print("Exact duplicate rows:", raw.duplicated().sum())

    title("Missing values BEFORE cleaning")
    before = analysis.missing_report(raw)
    print(before)

    title("Outlier detection (IQR) on raw data")
    out_cols = ["Study_Hours_Per_Week", "Statistics", "Attendance_Pct"] + \
               [s for s in SUBJECTS if s != "Statistics"]
    print(analysis.outlier_report(raw, out_cols))
    charts.outlier_boxplots(raw)

    title("CLEANING")
    clean, log = analysis.clean_data(raw)
    print(log)
    title("Missing values AFTER cleaning")
    after = analysis.missing_report(clean)
    print("None left!" if after.empty else after)

    df = analysis.add_columns(clean)
    df = analysis.merge_departments(df, dept)

    title("Top 10 students")
    print(df.sort_values("Total", ascending=False).head(10)
            [["Student_ID", "Name", "Department", "Total", "Average", "Grade"]].to_string(index=False))

    title("Groupby: Department / Section / Gender")
    tables = analysis.groupby_tables(df)
    for k, v in tables.items():
        print(f"\n-- {k} --\n{v}")
    print("\n-- Department with HOD & Block (merged) --")
    print(df.groupby(["Department", "HOD", "Block"])["Average"].mean().round(2))

    title("PART 4 - NumPy")
    np_info = numpy_part.run_numpy(df)

    title("PART 6 - Statistics of Average")
    stats = analysis.describe_average(df)
    for k, v in stats.items():
        print(f"{k:10}{v:10.3f}")
    corr, cov = analysis.corr_cov(df)
    print("\nCorrelation\n", corr, "\n\nCovariance\n", cov)

    ins = analysis.build_insights(df)
    title("INSIGHTS")
    for k, v in ins.items():
        print(k, ":", v)

    # ---- deliverables
    out = df.copy()
    out["Exam_Date"] = out["Exam_Date"].dt.strftime("%Y-%m-%d")
    loader.save_clean_csv(out, "cleaned_students.csv")
    summary = {"cleaning_log": log, "average_statistics": stats,
               "correlation": corr.to_dict(), "covariance": cov.to_dict(),
               "department_average": tables["department"]["mean"].to_dict(),
               "numpy": np_info, "insights": ins,
               "missing_before": before["missing"].to_dict(),
               "missing_after": after["missing"].to_dict()}
    loader.save_summary_json(summary, "summary.json")
    charts.dashboard(df, "dashboard.png")
    print("[OK] dashboard.png and outlier_boxplots.png saved")


if __name__ == "__main__":
    main()
