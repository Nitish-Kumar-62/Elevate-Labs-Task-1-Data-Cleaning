import pandas as pd

df = pd.read_csv("raw_dataset.csv", sep=None, engine="python")

# Check missing values and duplicates
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

# Clean column names
df.columns = (
    df.columns.astype(str)
    .str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

# Remove extra spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

# Convert date column
if "dt_customer" in df.columns:
    df["dt_customer"] = pd.to_datetime(
        df["dt_customer"], dayfirst=True, errors="coerce"
    )

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing income values with median
if "income" in df.columns:
    df["income"] = df["income"].fillna(df["income"].median())

# Save cleaned dataset
df.to_csv("cleaned_customer_personality_analysis.csv", index=False)

print("Data cleaning completed successfully.")
