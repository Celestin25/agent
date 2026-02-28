import os
import markdown
from xhtml2pdf import pisa

# Configuration
BASE_DIR = r"c:\Users\Lenovo\.gemini\antigravity\brain\bc3ceac7-23f0-4f65-9027-a15130e01e01\GoNow_Data_Story"
OUTPUT_PDF = os.path.join(BASE_DIR, "GoNow_Onboarding_Book.pdf")

# CSS Styling for the PDF (Professional Book Look)
CSS = """
<style>
    @page {
        size: letter;
        margin: 2.5cm;
        @frame footer_frame {           /* Static Frame */
            -pdf-frame-content: footerContent;
            bottom: 1cm;
            margin-left: 1cm;
            margin-right: 1cm;
            height: 1cm;
        }
    }
    
    body {
        font-family: "Times New Roman", Times, serif; /* Standard Book Font */
        font-size: 11pt;
        line-height: 1.5;
        color: #222;
        text-align: justify;
    }

    h1 {
        font-family: Helvetica, sans-serif; /* Headers can remain sans-serif for contrast */
        color: #2c3e50;
        border-bottom: 2px solid #333;
        padding-bottom: 5px;
        margin-top: 40px;
        font-size: 24pt;
    }

    h2 {
        font-family: Helvetica, sans-serif;
        color: #444;
        margin-top: 30px;
        font-size: 18pt;
        border-bottom: 1px solid #ddd;
    }

    h3 {
        font-family: Helvetica, sans-serif;
        color: #666;
        margin-top: 20px;
        font-size: 14pt;
        font-style: italic;
    }

    p {
        margin-bottom: 10px;
    }

    blockquote {
        background: #f9f9f9;
        border-left: 4px solid #555;
        margin: 1.5em 20px;
        padding: 10px 20px;
        font-style: italic;
        color: #444;
        font-family: "Georgia", serif;
    }

    img {
        max-width: 100%;
        height: auto;
        margin: 20px auto;
        display: block;
        border: 1px solid #eee;
        box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
    }
    
    .caption {
        text-align: center;
        font-size: 9pt;
        color: #777;
        margin-top: -15px;
        margin-bottom: 25px;
        font-style: italic;
    }

    .page-break {
        page-break-after: always;
    }

    /* Title Page Styling */
    .title-page {
        text-align: center;
        padding-top: 30%;
        page-break-after: always;
    }
    .title-page h1 {
        border: none;
        font-size: 48pt;
        color: #000;
        margin-bottom: 20px;
        font-family: "Times New Roman", Times, serif;
    }
    .title-page h2 {
        font-size: 24pt;
        color: #555;
        border: none;
        font-weight: normal;
        margin-top: 0;
        font-family: "Times New Roman", Times, serif;
    }
    .author {
        margin-top: 100px;
        font-size: 12pt;
        color: #888;
    }

    /* Table of Contents Styling */
    pdftoc {
        color: #000;
        font-family: "Times New Roman", Times, serif;
    }
    pdftoc.pdftoclevel0 {
        font-weight: bold;
        margin-top: 5px; /* Reduced from 15px */
        font-size: 13pt;
        border-bottom: 1px dotted #ccc;
    }
    pdftoc.pdftoclevel1 {
        margin-left: 15px;
        font-size: 11pt;
        color: #444;
        margin-top: 0px;
    }
    pdftoc.pdftoclevel2 {
        display: none;
    }
    
    /* Code Blocks */
    code {
        background-color: #f5f5f5;
        padding: 2px 4px;
        border-radius: 3px;
        font-family: "Courier New", Courier, monospace;
        font-size: 0.9em;
    }
    pre {
        background-color: #f5f5f5;
        padding: 15px;
        border-radius: 5px;
        border: 1px solid #ddd;
        overflow-x: auto;
    }
</style>
"""

def generate_pdf():
    # 1. Define Chapters with Human-Readable Titles for ToC (implied by content headers)
    chapters = [
        "01_Executive_Summary.md",
        "02_Market_Taxonomy.md",
        "03_The_Business_Model.md",
        "04_Growth_Engine.md",
        "05_Product_Architecture.md",
        "06_North_Star_Metrics.md",
        "07_Engineering_Handbook.md",
        "08_Marketing_Operations.md",
        "09_Sales_Manual.md",
        "10_Product_and_Data.md",
        "11_Admin_and_Support.md"
    ]

    # 2. Build HTML Content
    full_html = "<html><head>" + CSS + "</head><body>"
    
    # Title Page
    full_html += """
    <div class="title-page">
        <h1>GoNow Data Story</h1>
        <h2>The Onboarding Book</h2>
        <div class="author">
            <p>Version 2.0</p>
            <p>GoNow Inc.</p>
        </div>
    </div>
    """
    
    # Table of Contents
    full_html += """
    <div class="page-break"></div>
    <h1>Table of Contents</h1>
    <pdf:toc />
    <div class="page-break"></div>
    """

    # Footer Content
    full_html += """
    <div id="footerContent">
        <div style="text-align: right; font-size: 9pt; color: #888;">
            Page <pdf:pagenumber />
        </div>
    </div>
    """

    for chapter_file in chapters:
        file_path = os.path.join(BASE_DIR, chapter_file)
        if os.path.exists(file_path):
            print(f"Processing {chapter_file}...")
            with open(file_path, "r", encoding="utf-8") as f:
                md_content = f.read()
                
            # Convert MD to HTML
            html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
            
            # Add to full HTML
            full_html += f"<div class='chapter'>{html_content}</div>"
            full_html += "<div class='page-break'></div>"
        else:
            print(f"Warning: Chapter {chapter_file} not found at {file_path}")

    full_html += "</body></html>"

    # 3. Generate PDF
    print(f"Generating PDF at {OUTPUT_PDF}...")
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
    # remove any confusing prefix if present
    if uri.startswith("file:///"):
        uri = uri[8:]
        
    path = os.path.join(BASE_DIR, uri)
    
    # Check if this is one of our generated images
    if not os.path.isfile(path):
        # Fallback check for filenames directly in BASE_DIR if simple filename
        basename = os.path.basename(uri)
        fallback_path = os.path.join(BASE_DIR, basename)
        if os.path.isfile(fallback_path):
            return fallback_path
            
        print(f"Image not found: {path} (URI: {uri})")
        return None
        
    return path

if __name__ == "__main__":
    generate_pdf()
