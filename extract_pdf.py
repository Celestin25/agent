import pypdf

pdf_path = r'c:\Users\Lenovo\agent\Towards collective Intelligence.pdf'
output_path = r'c:\Users\Lenovo\agent\pdf_content.txt'

try:
    with open(pdf_path, 'rb') as file:
        reader = pypdf.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
            
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
        
    print(f"Successfully wrote text to {output_path}")

except Exception as e:
    print(f"Error: {e}")
