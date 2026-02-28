import pandas as pd
import os

def read_excel(file_path):
    print(f"Reading {file_path}...")
    try:
        xl = pd.ExcelFile(file_path)
        for sheet in xl.sheet_names:
            print(f"\n--- Sheet: {sheet} ---")
            df = xl.parse(sheet)
            print(df.head(20).to_string())
            print("...")
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

if __name__ == "__main__":
    file_path = r"c:\Users\Lenovo\agent\App Content, Tags & Rules.xlsx"
    output_file = "app_content_rules.txt"
    print(f"Reading {file_path}...")
    try:
        xl = pd.ExcelFile(file_path)
        with open(output_file, "w", encoding="utf-8") as f:
            for sheet in xl.sheet_names:
                f.write(f"\n--- Sheet: {sheet} ---\n")
                df = xl.parse(sheet)
                # Drop rows where all elements are NaN
                df = df.dropna(how='all')
                
                # Write columns
                f.write(f"Columns: {df.columns.tolist()}\n")
                # Write first 50 rows (increased from 20)
                f.write(df.head(50).to_string())
                f.write("\n")
        print(f"Successfully wrote content to {output_file}")
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
