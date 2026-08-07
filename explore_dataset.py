import pandas as pd

# load datasets
enron = pd.read_csv("dataset/Enron.csv")
ling = pd.read_csv("dataset/Ling.csv")
nazario = pd.read_csv("dataset/Nazario.csv")

datasets= {
    "Enron": enron,
    "Ling": ling,
    "Nazario": nazario
}

for name, df in datasets.items() :
    print("=" * 60)
    print(f"{name} Dataset")
    print("=" * 60)

    print(f"Shape: {df.shape}")

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())
    
    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\n")