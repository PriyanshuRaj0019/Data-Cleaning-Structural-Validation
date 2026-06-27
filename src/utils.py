import pandas as pd

def missing_summary(df):

    return pd.DataFrame({
        "Missing Values": df.isnull().sum(),
        "Percentage":
            round(df.isnull().mean()*100,2)
    }).sort_values(
        by="Percentage",
        ascending=False
    )


def duplicate_summary(df):

    return df.duplicated().sum()