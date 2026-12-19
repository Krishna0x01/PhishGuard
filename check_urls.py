import pandas as pd

df = pd.read_csv("dataset/phishing_urls.csv")

print("Dataset shape:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nFirst 5 records:")
print(df.head())

print("\nLabel distribution:")
for col in df.columns:
    if col.lower() in ["label", "type", "class"]:
        print(df[col].value_counts())