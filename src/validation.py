import pandas as pd

def validate_dataset(df):
    print("="*60)
    print("DATA VALIDATION REPORT")
    print("="*60)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("Duplicate Object IDs:",
          df["Object ID"].duplicated().sum())

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nData Types")
    print(df.dtypes)

    print("\nValidation Completed Successfully.")