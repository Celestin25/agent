import sys

def extract_text_to_file(pdf_path, output_path):
    try:
        from pypdf import PdfReader
    except ImportError:
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            print("Error: Neither pypdf nor PyPDF2 is installed.")
            return

    try:
        reader = PdfReader(pdf_path)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"--- Extracting text from {pdf_path} ---\n")
            for i, page in enumerate(reader.pages):
                f.write(f"\n--- Page {i+1} ---\n")
                text = page.extract_text()
                if text:
                    f.write(text)
                else:
                    f.write("[No text found on this page]")
        print(f"Successfully wrote content to {output_path}")
    except Exception as e:
        print(f"Error reading PDF: {e}")

if __name__ == "__main__":
    extract_text_to_file(r"c:\Users\Lenovo\agent\CRM Database Analysis.pdf", r"c:\Users\Lenovo\agent\crm_analysis_content.txt")
