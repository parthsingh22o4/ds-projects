import pandas as pd
import numpy as np
from google.colab import files

# ---------------- FILE UPLOAD ---------------- #

print("Upload your CSV dataset file")

uploaded = files.upload()

# Get uploaded file name safely
file_names = list(uploaded.keys())

if len(file_names) == 0:
    print("No file uploaded.")
    exit()

file_name = file_names[0]

# ---------------- LOAD DATASET ---------------- #

try:
    df = pd.read_csv(file_name)

    print("\n=========== ORIGINAL DATASET ===========\n")
    print(df.head())

    print("\n=========== DATASET INFO ===========\n")
    df.info()

    print("\n=========== NULL VALUES BEFORE CLEANING ===========\n")
    print(df.isnull().sum())

    # ---------------- DATA CLEANING ---------------- #

    numeric_columns = []

    for column in df.columns:

        if (
            "amount" in column.lower()
            or "order" in column.lower()
            or "price" in column.lower()
            or "cost" in column.lower()
            or "total" in column.lower()
        ):

            # Check if column is numeric
            if pd.api.types.is_numeric_dtype(df[column]):
                numeric_columns.append(column)

    # Replace NULL values in numeric columns with average

    for column in numeric_columns:

        average_value = df[column].mean()

        df[column] = df[column].fillna(average_value)

        print(f"\nAverage replaced in -> {column}")
        print(f"Average value used -> {average_value}")

    # Replace remaining NULL values with "NULL"

    remaining_columns = [col for col in df.columns if col not in numeric_columns]

    for column in remaining_columns:

        df[column] = df[column].fillna("NULL")

    # ---------------- CLEANED OUTPUT ---------------- #

    print("\n=========== CLEANED DATASET ===========\n")
    print(df.head())

    print("\n=========== NULL VALUES AFTER CLEANING ===========\n")
    print(df.isnull().sum())

    # ---------------- SAVE CLEANED FILE ---------------- #

    cleaned_file = "cleaned_shopping_data.csv"

    df.to_csv(cleaned_file, index=False)

    print("\nCleaned dataset saved successfully")
    print(f"Saved File -> {cleaned_file}")

    # ---------------- DOWNLOAD FILE ---------------- #

    files.download(cleaned_file)

except FileNotFoundError:
    print("File not found. Please upload a valid CSV file.")

except pd.errors.EmptyDataError:
    print("Uploaded file is empty.")

except pd.errors.ParserError:
    print("Error while reading CSV file.")

except Exception as e:
    print(f"Unexpected Error : {e}")