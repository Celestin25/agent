import os
import zipfile
import pandas as pd
import glob
from docx import Document

OUTPUT_FILE = r"c:\Users\Lenovo\agent\analysis_output.txt"

def list_zip_contents(zip_path, f):
    f.write(f"\n\n--- Contents of {zip_path} ---\n")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            for file_info in zip_ref.infolist():
                f.write(f"{file_info.filename} ({file_info.file_size} bytes)\n")
    except Exception as e:
        f.write(f"Error reading zip: {e}\n")

def read_csv_head(csv_path, f):
    f.write(f"\n\n--- Head of {csv_path} ---\n")
    try:
        df = pd.read_csv(csv_path)
        f.write(f"Shape: {df.shape}\n")
        f.write(f"Columns: {df.columns.tolist()}\n")
        f.write(df.head(20).to_string())
    except Exception as e:
        f.write(f"Error reading CSV: {e}\n")

def read_excel_content(xlsx_path, f):
    f.write(f"\n\n--- Content of {xlsx_path} ---\n")
    try:
        xls = pd.ExcelFile(xlsx_path)
        f.write(f"Sheet names: {xls.sheet_names}\n")
        for sheet in xls.sheet_names:
            f.write(f"\nSheet: {sheet}\n")
            df = pd.read_excel(xlsx_path, sheet_name=sheet, nrows=20)
            f.write(f"Columns: {df.columns.tolist()}\n")
            f.write(df.to_string())
    except Exception as e:
        f.write(f"Error reading Excel: {e}\n")

def read_docx_content(docx_path, f):
    f.write(f"\n\n--- Content of {docx_path} ---\n")
    try:
        doc = Document(docx_path)
        full_text = []
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
        f.write("\n".join(full_text[:50])) # First 50 paragraphs
        if len(full_text) > 50:
            f.write("\n...[truncated]...\n")
    except Exception as e:
        f.write(f"Error reading DOCX: {e}\n")

if __name__ == "__main__":
    base_dir = r"c:\Users\Lenovo\agent"
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        # Zip
        zip_files = glob.glob(os.path.join(base_dir, "*.zip"))
        for zf in zip_files:
            list_zip_contents(zf, f)

        # CSV
        csv_files = glob.glob(os.path.join(base_dir, "*.csv"))
        for cf in csv_files:
            read_csv_head(cf, f)

        # Excel
        xlsx_files = glob.glob(os.path.join(base_dir, "*.xlsx"))
        for xf in xlsx_files:
            read_excel_content(xf, f)

        # Docx
        docx_files = glob.glob(os.path.join(base_dir, "*.docx"))
        for df_path in docx_files:
            read_docx_content(df_path, f)

    print(f"Analysis complete. Output written to {OUTPUT_FILE}")
