
import pandas as pd

file_path = "dataset/phishing_emails.csv"

df = pd.read_csv(file_path)

print("DATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 EMAILS:")
print(df.head())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nLABEL DISTRIBUTION:")

for col in df.columns:
    if "label" in col.lower() or "type" in col.lower() or "class" in col.lower():
        print(df[col].value_counts())
