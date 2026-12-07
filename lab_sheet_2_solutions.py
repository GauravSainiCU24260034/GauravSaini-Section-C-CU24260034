"""
Course : BCA - Python Libraries and Applications
Lab Sheet 2 : Pandas - Solutions (Q1 to Q33 + Challenge Question)

Run:  python lab_sheet_2_solutions.py
Requires: pandas, openpyxl  (pip install pandas openpyxl)
"""

import numpy as np
import pandas as pd


def q(n, title):
    print(f"\n{'=' * 70}\nQ{n}. {title}\n{'=' * 70}")


# ---------------------------------------------------------------------
# Create the DataFrame
# ---------------------------------------------------------------------
data = {
    "RollNo": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Amit", "Neha", "Rahul", "Priya",
             "Rohan", "Kavya", "Arjun", "Simran"],
    "Department": ["BCA", "BCA", "MCA", "BCA",
                   "MCA", "MCA", "BCA", "MCA"],
    "Age": [20, 21, 22, 20, 23, 22, 21, 24],
    "Marks": [85, 92, 67, 78, 88, 95, 55, 73],
}
df = pd.DataFrame(data)

# =====================================================================
# LEVEL 1 - BASIC
# =====================================================================

q(1, "Display the complete DataFrame")
print(df)

q(2, "First 3 records")
print(df.head(3))

q(3, "Last 2 records")
print(df.tail(2))

q(4, "Number of rows and columns")
rows, cols = df.shape
print("Shape:", df.shape)
print(f"Rows = {rows}, Columns = {cols}")

q(5, "All column names")
print(list(df.columns))

q(6, "Data types of all columns")
print(df.dtypes)

q(7, "Only the Name column")
print(df["Name"])

q(8, "Name and Marks")
print(df[["Name", "Marks"]])

# =====================================================================
# LEVEL 2 - SELECTION AND FILTERING
# =====================================================================

q(9, "Students who scored more than 80")
print(df[df["Marks"] > 80])

q(10, "Students who scored less than 70")
print(df[df["Marks"] < 70])

q(11, "Students whose marks are between 70 and 90")
print(df[df["Marks"].between(70, 90)])          # inclusive of 70 and 90

q(12, "Students belonging to the BCA department")
print(df[df["Department"] == "BCA"])

q(13, "MCA students who scored more than 80")
print(df[(df["Department"] == "MCA") & (df["Marks"] > 80)])

q(14, "Students whose age is greater than 21")
print(df[df["Age"] > 21])

# =====================================================================
# LEVEL 3 - DATA ANALYSIS
# =====================================================================

q(15, "Average marks")
print("Average marks:", df["Marks"].mean())

q(16, "Maximum marks")
print("Maximum marks:", df["Marks"].max())

q(17, "Minimum marks")
print("Minimum marks:", df["Marks"].min())

q(18, "Median marks")
print("Median marks:", df["Marks"].median())

q(19, "Number of students who scored above 75")
print("Count:", (df["Marks"] > 75).sum())

q(20, "Average marks of BCA students")
print("BCA average:", df.loc[df["Department"] == "BCA", "Marks"].mean())

q(21, "Average marks of MCA students")
print("MCA average:", df.loc[df["Department"] == "MCA", "Marks"].mean())

q(22, "Highest-scoring student")
top = df.loc[df["Marks"].idxmax()]
print(top)
print(f"\n{top['Name']} scored the highest: {top['Marks']}")

# =====================================================================
# LEVEL 4 - DATA MANIPULATION
# =====================================================================

q(23, "Add Bonus column (5 marks for every student)")
df["Bonus"] = 5
print(df)

q(24, "FinalMarks = Marks + Bonus")
df["FinalMarks"] = df["Marks"] + df["Bonus"]
print(df[["Name", "Marks", "Bonus", "FinalMarks"]])

q(25, "Result column (>= 40 Pass, else Fail)")
df["Result"] = np.where(df["Marks"] >= 40, "Pass", "Fail")
print(df[["Name", "Marks", "Result"]])


def get_grade(m):
    if m >= 90:
        return "A+"
    elif m >= 80:
        return "A"
    elif m >= 70:
        return "B"
    elif m >= 60:
        return "C"
    return "D"


q(26, "Grade column")
df["Grade"] = df["Marks"].apply(get_grade)
print(df[["Name", "Marks", "Grade"]])

# =====================================================================
# LEVEL 5 - RANKING
# =====================================================================

q(27, "Sort students by marks (highest to lowest)")
print(df.sort_values("Marks", ascending=False))

q(28, "Top 3 students")
print(df.nlargest(3, "Marks"))

q(29, "Rank column based on marks")
df["Rank"] = df["Marks"].rank(ascending=False).astype(int)
print(df[["Rank", "Name", "Marks"]].sort_values("Rank"))

# =====================================================================
# LEVEL 6 - GROUP ANALYSIS
# =====================================================================

q(30, "Number of students in each department")
print(df.groupby("Department")["Marks"].count())

q(31, "Average marks of each department")
print(df.groupby("Department")["Marks"].mean())

q(32, "Maximum marks in each department")
print(df.groupby("Department")["Marks"].max())

q(33, "Minimum marks in each department")
print(df.groupby("Department")["Marks"].min())

print("\nAll four together:")
print(df.groupby("Department")["Marks"].agg(["count", "mean", "max", "min"]))

# =====================================================================
# CHALLENGE QUESTION - FINAL MERIT LIST
# =====================================================================

print(f"\n{'=' * 70}\nCHALLENGE: Final merit list -> student_merit_list.xlsx\n{'=' * 70}")

merit = (
    df[["Rank", "RollNo", "Name", "Department", "Marks", "Grade", "Result"]]
    .sort_values("Marks", ascending=False)
    .reset_index(drop=True)
)
print(merit.to_string(index=False))

merit.to_excel("student_merit_list.xlsx", index=False, sheet_name="Merit List")
print("\nExported to student_merit_list.xlsx")

# Optional check: read the file back
print("\nRead-back check:")
print(pd.read_excel("student_merit_list.xlsx").head())
