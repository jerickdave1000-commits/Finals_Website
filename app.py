
from pathlib import Path
from io import BytesIO, StringIO
import pandas as pd
from flask import Flask, render_template, send_file, request

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_FOLDER = BASE_DIR / "Student_data"

ORIGINAL_DATASET_FILENAME = r"C:\Users\user\COMPROG\Finals_WebG11\Student_data\Student_data.csv"
CLEANED_DATASET_PATH = DATA_FOLDER / "cleaned_dataset.csv"
ORIGINAL_DATASET_PATH = DATA_FOLDER / ORIGINAL_DATASET_FILENAME

if CLEANED_DATASET_PATH.exists():
    DATASET_PATH = CLEANED_DATASET_PATH
else:
    DATASET_PATH = ORIGINAL_DATASET_PATH

if not DATASET_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

df = pd.read_csv(DATASET_PATH)

required_columns = [
    "Student_ID",
    "Gender",
    "Age",
    "Major",
    "Attendance_Pct",
    "Study_Hours_Per_Day",
    "Previous_CGPA",
    "Sleep_Hours",
    "Social_Hours_Week",
    "Final_CGPA"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")


@app.route("/")
def home():

    summary = {
        "total_students": len(df),
        "average_cgpa": round(df["Final_CGPA"].mean(), 2),
        "average_attendance": round(df["Attendance_Pct"].mean(), 2),
        "average_study_hours": round(df["Study_Hours_Per_Day"].mean(), 2),
        "average_sleep": round(df["Sleep_Hours"].mean(), 2)
    }

    major_cgpa = (
        df.groupby("Major")["Final_CGPA"]
        .mean()
        .round(2)
        .to_dict()
    )

    major_counts = df["Major"].value_counts().to_dict()

    scatter_data = (
        df[["Study_Hours_Per_Day", "Final_CGPA"]]
        .dropna()
        .rename(columns={
            "Study_Hours_Per_Day": "x",
            "Final_CGPA": "y"
        })
        .to_dict(orient="records")
    )

    dataset_info = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    }

    majors = sorted(
        df["Major"].dropna().astype(str).unique().tolist()
    )

    show_all = request.args.get("show") == "all"

    if show_all:
        preview = df.to_dict(orient="records")
    else:
        preview = df.head(30).to_dict(orient="records")
    columns = df.columns.tolist()

    # DAY 3: STATISTICAL ANALYSIS
    numeric_df = df.select_dtypes(include="number")

    statistics = (
        numeric_df.describe()
        .round(2)
        .to_dict()
    )

    # DAY 3: CORRELATION ANALYSIS
    correlation_matrix = (
        numeric_df.corr()
        .round(2)
        .to_dict()
    )

    # DAY 3: AUTOMATIC INSIGHTS
    study_correlation = df[
        ["Study_Hours_Per_Day", "Final_CGPA"]
    ].corr().iloc[0, 1]

    attendance_correlation = df[
        ["Attendance_Pct", "Final_CGPA"]
    ].corr().iloc[0, 1]

    sleep_correlation = df[
        ["Sleep_Hours", "Final_CGPA"]
    ].corr().iloc[0, 1]

    insights = []

    insights.append(
        f"The average final CGPA is {summary['average_cgpa']}."
    )

    insights.append(
        f"The average study time is "
        f"{summary['average_study_hours']} hours per day."
    )

    insights.append(
        f"The average attendance rate is "
        f"{summary['average_attendance']}%."
    )

    insights.append(
        f"Study hours and Final CGPA have a correlation "
        f"of {round(study_correlation, 2)}."
    )

    insights.append(
        f"Attendance and Final CGPA have a correlation "
        f"of {round(attendance_correlation, 2)}."
    )

    insights.append(
        f"Sleep hours and Final CGPA have a correlation "
        f"of {round(sleep_correlation, 2)}."
    )

    return render_template(
        "index.html",
        summary=summary,
        major_cgpa=major_cgpa,
        major_counts=major_counts,
        scatter_data=scatter_data,
        preview=preview,
        columns=columns,
        dataset_info=dataset_info,
        majors=majors,
        statistics=statistics,
        correlation_matrix=correlation_matrix,
        insights=insights
    )


# DAY 3: DOWNLOAD DATASET
@app.route("/download")
def download_dataset():

    return send_file(
        DATASET_PATH,
        as_attachment=True,
        download_name="student_dataset.csv"
    )


if __name__ == "__main__":
    app.run(debug=True)
 
# DAY 3: DOWNLOAD ANALYSIS REPORT
@app.route("/download-analysis")
def download_analysis():

    numeric_df = df.select_dtypes(include="number")

    statistics_report = numeric_df.describe().round(2)
    correlation_report = numeric_df.corr().round(2)

    report = StringIO()

    report.write("STATISTICAL SUMMARY\n")
    statistics_report.to_csv(report)

    report.write("\nCORRELATION MATRIX\n")
    correlation_report.to_csv(report)

    file_data = BytesIO(report.getvalue().encode("utf-8-sig"))
    file_data.seek(0)

    return send_file(
        file_data,
        mimetype="text/csv",
        as_attachment=True,
        download_name="student_analysis_report.csv"
    )
