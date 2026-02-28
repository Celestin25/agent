import os
import markdown
from xhtml2pdf import pisa

# Configuration
BASE_DIR = r"c:\Users\Lenovo\.gemini\antigravity\brain\1b91b7d2-38cc-44f8-9469-cfe7c192c968\GoNow_Data_Story"
OUTPUT_PDF = os.path.join(BASE_DIR, "GoNow_Data_Story_Book.pdf")

# CSS Styling for the PDF
CSS = """
<style>
    @page {
        size: letter;
        margin: 2cm;
    }
    body {
        font-family: Helvetica, sans-serif;
        line-height: 1.5;
        color: #333;
    }
    h1 {
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 10px;
        margin-top: 30px;
    }
    h2 {
        color: #e67e22;
        margin-top: 20px;
    }
    h3 {
        color: #7f8c8d;
    }
    blockquote {
        background: #f9f9f9;
        border-left: 10px solid #ccc;
        margin: 1.5em 10px;
        padding: 0.5em 10px;
        font-style: italic;
    }
    img {
        max-width: 100%;
        height: auto;
        margin: 20px 0;
    }
    .page-break {
        page-break-after: always;
    }
    .title-page {
        text-align: center;
        padding-top: 200px;
    }
    .title-page h1 {
        border: none;
        font-size: 36px;
        color: #2c3e50;
    }
    .title-page h2 {
        font-size: 24px;
        color: #7f8c8d;
    }
</style>
"""

def generate_pdf():
    # 1. Define Chapters
    chapters = [
        "00_Executive_Summary.md",
        "01_Market_Taxonomy.md",
        "02_The_Business_Model.md",
        "03_Growth_Engine.md",
        "04_Product_Architecture.md",
        "05_North_Star_Metrics.md"
    ]

    # 2. Build HTML Content
    full_html = "<html><head>" + CSS + "</head><body>"
    
    # Title Page
    full_html += """
    <div class="title-page">
        <h1>GoNow Data Story</h1>
        <h2>Onboarding & Strategy Guide</h2>
        <p>Generated for Internal Use</p>
    </div>
    <div class="page-break"></div>
    """

    for chapter_file in chapters:
        file_path = os.path.join(BASE_DIR, chapter_file)
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                md_content = f.read()
                
            # Convert MD to HTML
            html_content = markdown.markdown(md_content, extensions=['tables'])
            
            # Add to full HTML
            full_html += f"<div class='chapter'>{html_content}</div>"
            full_html += "<div class='page-break'></div>"
        else:
            print(f"Warning: Chapter {chapter_file} not found.")

    full_html += "</body></html>"

    # 3. Generate PDF
    with open(OUTPUT_PDF, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(full_html, dest=pdf_file, link_callback=link_callback)

    if pisa_status.err:
        print(f"Error generating PDF: {pisa_status.err}")
    else:
        print(f"PDF successfully generated at: {OUTPUT_PDF}")

def link_callback(uri, rel):
    """
    Convert HTML relative paths to absolute file paths for xhtml2pdf.
    """
    if uri.startswith("http"):
        return uri
        
    # Handle local file paths
    # The uri might be just the filename (e.g. 'market_diversity.png')
    # We need to join it with BASE_DIR
    path = os.path.join(BASE_DIR, uri)
    
    if not os.path.isfile(path):
        print(f"Image not found: {path} (URI: {uri})")
        return None
        
    return path

if __name__ == "__main__":
    generate_pdf()
