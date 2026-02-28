import markdown
import os
from datetime import datetime

# Check if reportlab is available, if not, we will generate a print-ready HTML
try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    HAS_REPORTLAB = True
except ImportError:
    HAS_REPORTLAB = False

CONTENT_PATH = r"C:\Users\Lenovo\.gemini\antigravity\brain\e5877358-db73-4a78-aa8a-0ff5902f83f4\vendor_payment_research.md"
OUTPUT_DIR = r"C:\Users\Lenovo\agent"
OUTPUT_PDF = os.path.join(OUTPUT_DIR, "Executive_Report_Vendor_Payments.pdf")
OUTPUT_HTML = os.path.join(OUTPUT_DIR, "Executive_Report_Vendor_Payments.html")

def read_markdown(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def generate_html_report(md_content):
    """
    Generates a high-quality HTML file with CSS designed for printing to PDF.
    This is often more reliable for complex formatting (tables, footnotes) than basic PDF libs.
    """
    html_body = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
    
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Executive Report: Vendor Payment Strategy</title>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&family=Merriweather:wght@300;400;700&display=swap');
            
            body {{
                font-family: 'Merriweather', serif;
                line-height: 1.6;
                color: #333;
                max-width: 800px;
                margin: 0 auto;
                padding: 40px;
                background-color: #fff;
            }}
            
            h1, h2, h3 {{
                font-family: 'Roboto', sans-serif;
                color: #2c3e50;
            }}
            
            h1 {{
                font-size: 28px;
                border-bottom: 2px solid #2c3e50;
                padding-bottom: 10px;
                margin-top: 0;
            }}
            
            h2 {{
                font-size: 20px;
                margin-top: 30px;
                border-bottom: 1px solid #eee;
                padding-bottom: 5px;
            }}
            
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
                font-family: 'Roboto', sans-serif;
                font-size: 14px;
            }}
            
            th {{
                background-color: #f8f9fa;
                border-bottom: 2px solid #dee2e6;
                text-align: left;
                padding: 12px;
                font-weight: bold;
            }}
            
            td {{
                border-bottom: 1px solid #dee2e6;
                padding: 12px;
                vertical-align: top;
            }}
            
            blockquote {{
                background: #f9f9f9;
                border-left: 5px solid #ccc;
                margin: 1.5em 10px;
                padding: 0.5em 10px;
                font-style: italic;
            }}

            .meta {{
                font-family: 'Roboto', sans-serif;
                font-size: 0.9em;
                color: #666;
                margin-bottom: 40px;
                border-left: 4px solid #007bff;
                padding-left: 15px;
            }}
            
            @media print {{
                body {{
                    padding: 0;
                    margin: 2cm;
                }}
                a {{
                    text-decoration: none;
                    color: #000;
                }}
            }}
        </style>
    </head>
    <body>
        <div class="meta">
            <p><strong>CONFIDENTIAL EXECUTIVE BRIEF</strong><br>
            Generated: {datetime.now().strftime('%B %d, %Y')}<br>
            Subject: Vendor Market Analysis</p>
        </div>
        {html_body}
    </body>
    </html>
    """
    
    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_template)
    print(f"Generated Print-Ready HTML Report: {OUTPUT_HTML}")
    return OUTPUT_HTML

def main():
    if not os.path.exists(CONTENT_PATH):
        print(f"Error: Could not find content file at {CONTENT_PATH}")
        return

    content = read_markdown(CONTENT_PATH)
    
    # We prefer HTML generation for "Minister-Quality" because it handles tables/fonts better 
    # than basic ReportLab without massive configuration.
    # The user can simply "Print to PDF" from the browser for a perfect result.
    generate_html_report(content)

if __name__ == "__main__":
    main()
