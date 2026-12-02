
from pathlib import Path
import pandas as pd

# Get the project folder location
BASE_DIR = Path(__file__).resolve().parent

# Dataset folder
DATA_FOLDER = BASE_DIR / "Student_data"

# Automatically find the CSV file inside Student_data
csv_files = list(DATA_FOLDER.glob("*.csv"))

if not csv_files:
    print("ERROR: No CSV file found inside Student_data!")
    print("Please place your original Kaggle CSV file inside that folder.")

else:
    # Select the original dataset
    DATASET_PATH = csv_files[0]

    print("=" * 50)
    print("STUDENT PERFORMANCE DATASET INSPECTION")
    print("=" * 50)

    # Load dataset
    df = pd.read_csv(DATASET_PATH)

    # Display dataset information
    print("\n1. FIRST 5 ROWS")
    print(df.head())

    print("\n2. DATASET INFORMATION")
    df.info()

    print("\n3. DATASET SHAPE")
    print(df.shape)

    print("\n4. COLUMN NAMES")
    print(df.columns.tolist())

    print("\n5. DATA TYPES")
    print(df.dtypes)

    print("\n6. MISSING VALUES")
    print(df.isnull().sum())

    print("\n7. DUPLICATE ROWS")
    print(df.duplicated().sum())

    print("\n8. STATISTICAL SUMMARY")
    print(df.describe())

    # Clean dataset
    df = df.drop_duplicates()

    # Save cleaned dataset
    OUTPUT_PATH = DATA_FOLDER / "cleaned_dataset.csv"

    df.to_csv(OUTPUT_PATH, index=False)

    print("\n" + "=" * 50)
    print("CLEANING COMPLETED")
    print("=" * 50)

    print("Original dataset:", DATASET_PATH.name)
    print("Cleaned dataset:", OUTPUT_PATH.name)
    print("Total cleaned rows:", len(df))
    print("Total columns:", len(df.columns))
    print("Saved location:", OUTPUT_PATH)

    print("\nFILES INSIDE STUDENT_DATA:")

    for file in DATA_FOLDER.iterdir():
        print("-", file.name)

    print("\nCleaned dataset successfully saved!")
