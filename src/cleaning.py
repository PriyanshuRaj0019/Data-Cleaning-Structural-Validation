from validation import validate_dataset

import pandas as pd
import numpy as np

df = pd.read_csv("../data/raw/MetObjects.csv",
                 low_memory=False)

clean_df = df.copy()

clean_df.drop_duplicates(inplace=True)

text_columns = clean_df.select_dtypes(include="object").columns

for col in text_columns:

    clean_df[col] = clean_df[col].str.strip()

clean_df.replace(
    ["", " ", "NA", "N/A", "None"],
    np.nan,
    inplace=True
)

validate_dataset(clean_df)

clean_df.to_csv(
    "../data/cleaned/cleaned_MetObjects.csv",
    index=False
)