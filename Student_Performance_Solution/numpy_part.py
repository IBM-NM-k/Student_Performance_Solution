"""numpy_part.py - Part 4: NumPy on the five subject columns."""
import numpy as np
from loader import SUBJECTS


def run_numpy(df):
    marks = df[SUBJECTS].to_numpy(dtype=float)                 # 2D array
    print(f"Shape: {marks.shape} | Dimensions: {marks.ndim} | Size: {marks.size}")

    reshaped = marks[: (marks.shape[0] // 5) * 5].reshape(-1, 5, 5)
    print("Reshaped (first 500 rows) to:", reshaped.shape)

    print("Mean per subject (axis=0):", dict(zip(SUBJECTS, marks.mean(axis=0).round(2))))
    print("Max  per subject (axis=0):", dict(zip(SUBJECTS, marks.max(axis=0))))
    print("Min  per subject (axis=0):", dict(zip(SUBJECTS, marks.min(axis=0))))
    print("Mean per student (axis=1), first 5:", marks.mean(axis=1)[:5].round(2))

    grace = np.minimum(marks + 5, 100)                          # broadcasting, cap 100
    print("Original first row:", marks[0], "-> with grace:", grace[0])
    print("Students who reach 100 after grace:", int((grace == 100).any(axis=1).sum()))
    return {"shape": list(marks.shape), "ndim": int(marks.ndim),
            "subject_means": dict(zip(SUBJECTS, marks.mean(axis=0).round(2)))}
