"""loader.py - Part 3: reading and writing files with exception handling."""
import json
import pandas as pd

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]
NUMERIC_COLS = ["Attendance_Pct", "Study_Hours_Per_Week"] + SUBJECTS


def load_csv(path):
    """Read a CSV safely. Returns a DataFrame, or None if loading failed."""
    df = None
    try:
        # keep_default_na=False so the text "None" (Extracurricular) is NOT read as missing
        df = pd.read_csv(path, keep_default_na=False, na_values=[""])
    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")
    except pd.errors.EmptyDataError:
        print(f"[ERROR] File is empty: {path}")
    except pd.errors.ParserError as err:
        print(f"[ERROR] Could not parse {path}: {err}")
    else:
        print(f"[OK] Loaded {path}: {df.shape[0]} rows x {df.shape[1]} columns")
        df = convert_numeric(df)
    finally:
        print(f"[INFO] Finished load attempt for {path}")
    return df


def convert_numeric(df):
    """Convert numeric columns; bad text values become NaN (and are reported)."""
    for col in NUMERIC_COLS:
        if col not in df.columns:
            continue
        before = df[col].isna().sum()
        try:
            df[col] = pd.to_numeric(df[col], errors="raise")
        except ValueError:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            print(f"[WARN] Bad values in '{col}' converted to NaN "
                  f"({df[col].isna().sum() - before} values)")
    return df


def save_clean_csv(df, path="cleaned_students.csv"):
    try:
        df.to_csv(path, index=False)
    except OSError as err:
        print(f"[ERROR] Could not write {path}: {err}")
    else:
        print(f"[OK] Cleaned data saved to {path}")


def save_summary_json(summary, path="summary.json"):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=4, default=float)
    except OSError as err:
        print(f"[ERROR] Could not write {path}: {err}")
    else:
        print(f"[OK] Summary saved to {path}")
