import pandas as pd
import os

# show available CSVs in current folder
csv_files = [f for f in os.listdir() if f.endswith(".csv")]

if not csv_files:
    print("No CSV files found in this folder.")
    exit()

print("\nAvailable CSV files:")
for i, f in enumerate(csv_files, 1):
    print(f"{i}. {f}")

# ask user which ones to merge
choices = input("\nEnter file numbers to merge (comma separated, e.g. 1,3,4): ")

# turn input into list of indexes
try:
    selected = [csv_files[int(i.strip()) - 1] for i in choices.split(",")]
except Exception as e:
    print("Invalid input:", e)
    exit()

print("\nMerging:", selected)

# merge them
dfs = [pd.read_csv(f) for f in selected]
merged = pd.concat(dfs, ignore_index=True)

out_name = input("\nEnter output file name (default = merged.csv): ").strip() or "merged.csv"
merged.to_csv(out_name, index=False)
print(f"\n✅ Merged {len(selected)} files into '{out_name}' successfully!")