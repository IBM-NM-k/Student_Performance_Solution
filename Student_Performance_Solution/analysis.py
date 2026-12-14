"""analysis.py - Parts 5 and 6: cleaning, feature creation, groupby, EDA, statistics."""
import numpy as np
import pandas as pd
from loader import SUBJECTS
from functions_oop import calculate_grade


# ---------------------------------------------------------------- EDA helpers
def missing_report(df):
    rep = pd.DataFrame({"missing": df.isna().sum(),
                        "percent": (df.isna().mean() * 100).round(2)})
    return rep[rep["missing"] > 0]


def iqr_bounds(series):
    q1, q3 = series.quantile(0.25), series.quantile(0.75)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def outlier_report(df, cols):
    rows = {}
    for c in cols:
        lo, hi = iqr_bounds(df[c].dropna())
        n = int(((df[c] < lo) | (df[c] > hi)).sum())
        rows[c] = {"lower": round(lo, 2), "upper": round(hi, 2), "outliers": n}
    return pd.DataFrame(rows).T


# -------------------------------------------------------------------- cleaning
def clean_data(raw):
    """Return (clean_df, log). Every step is recorded in the log dictionary."""
    log = {"rows_before": len(raw)}
    df = raw.copy()

    # 1. duplicates
    df = df.drop_duplicates().reset_index(drop=True)
    log["duplicates_removed"] = log["rows_before"] - len(df)

    # 2. text fixes
    df["Gender"] = df["Gender"].str.strip().str.title()
    df["Name"] = df["Name"].str.strip().str.title()
    df["Gender"] = df["Gender"].fillna("Unknown")
    df["Parental_Education"] = df["Parental_Education"].fillna("Unknown")

    # 3. outliers (IQR rule)
    lo, hi = iqr_bounds(df["Study_Hours_Per_Week"].dropna())
    bad = (df["Study_Hours_Per_Week"] < lo) | (df["Study_Hours_Per_Week"] > hi)
    log["study_hours_outliers"] = int(bad.sum())
    log["study_hours_bounds"] = [round(lo, 2), round(hi, 2)]
    df.loc[bad, "Study_Hours_Per_Week"] = np.nan        # impossible values -> re-fill below

    lo, hi = iqr_bounds(df["Statistics"])
    bad = (df["Statistics"] < lo) | (df["Statistics"] > hi)
    log["statistics_outliers"] = int(bad.sum())
    log["statistics_bounds"] = [round(lo, 2), round(hi, 2)]
    df["Statistics"] = df["Statistics"].clip(lo, hi)     # real marks, so cap (winsorise)

    # 4. missing numeric values -> median
    for c in ["Attendance_Pct", "Study_Hours_Per_Week"] + SUBJECTS:
        df[c] = df[c].fillna(df[c].median())

    # 5. date conversion
    df["Exam_Date"] = pd.to_datetime(df["Exam_Date"], format="%d-%m-%Y")
    log["rows_after"] = len(df)
    return df, log


def add_columns(df):
    df = df.copy()
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = (df["Total"] / len(SUBJECTS)).round(2)
    df["Grade"] = df["Average"].apply(calculate_grade)
    df["Result"] = np.where((df[SUBJECTS] >= 40).all(axis=1), "Pass", "Fail")
    df["At_Risk"] = (df["Average"] < 40) | (df["Attendance_Pct"] < 65)
    return df


def merge_departments(df, dept_df):
    return df.merge(dept_df, on="Department", how="left")


# ------------------------------------------------------------------ statistics
def describe_average(df):
    s = df["Average"]
    return {"mean": s.mean(), "median": s.median(), "mode": s.mode().iloc[0],
            "variance": s.var(), "std": s.std(),
            "p25": s.quantile(.25), "p50": s.quantile(.50),
            "p75": s.quantile(.75), "p90": s.quantile(.90)}


def corr_cov(df):
    cols = ["Study_Hours_Per_Week", "Attendance_Pct", "Average"]
    return df[cols].corr().round(3), df[cols].cov().round(3)


def groupby_tables(df):
    return {
        "department": df.groupby("Department")["Average"].agg(["count", "mean", "max"]).round(2)
                        .sort_values("mean", ascending=False),
        "section": df.groupby("Section")["Average"].mean().round(2),
        "gender": df.groupby("Gender")["Average"].mean().round(2),
    }


def build_insights(df):
    """Compute the five report insights from the cleaned data."""
    ins = {}
    ins["attendance_corr"] = round(df["Attendance_Pct"].corr(df["Average"]), 3)
    ins["study_corr"] = round(df["Study_Hours_Per_Week"].corr(df["Average"]), 3)
    dept = df.groupby("Department")["Average"].mean().round(2).sort_values(ascending=False)
    ins["dept_means"] = dept.to_dict()
    ins["subject_means"] = df[SUBJECTS].mean().round(2).sort_values().to_dict()
    ins["internet_means"] = df.groupby("Internet_Access")["Average"].mean().round(2).to_dict()
    ins["at_risk_count"] = int(df["At_Risk"].sum())
    ins["at_risk_pct"] = round(df["At_Risk"].mean() * 100, 1)
    ins["low_avg"] = int((df["Average"] < 40).sum())
    ins["low_att"] = int((df["Attendance_Pct"] < 65).sum())
    ins["pass_pct"] = round((df["Result"] == "Pass").mean() * 100, 1)
    ins["grade_counts"] = df["Grade"].value_counts().to_dict()
    ins["low_att_avg"] = round(df.loc[df.Attendance_Pct < 70, "Average"].mean(), 2)
    ins["high_att_avg"] = round(df.loc[df.Attendance_Pct >= 85, "Average"].mean(), 2)
    return ins
