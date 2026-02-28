from xhtml2pdf import pisa
import markdown
import os

def convert_md_to_pdf(source_md, output_pdf):
    print(f"Converting {source_md} to {output_pdf}...")
    
    # Read Markdown
    with open(source_md, 'r', encoding='utf-8') as f:
        md_text = f.read()
    
    # Convert to HTML
    html_content = markdown.markdown(md_text, extensions=['tables'])
    
    # Add simple styling
    full_html = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Helvetica, Arial, sans-serif; font-size: 12pt; line-height: 1.5; }}
            h1 {{ color: #2c3e50; border-bottom: 2px solid #2c3e50; padding-bottom: 10px; margin-top: 30px; }}
            h2 {{ color: #34495e; margin-top: 25px; }}
            h3 {{ color: #7f8c8d; }}
            table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #f2f2f2; }}
            code {{ background-color: #f8f9fa; padding: 2px 5px; border-radius: 3px; font-family: monospace; }}
            blockquote {{ border-left: 4px solid #ccc; margin: 1.5em 10px; padding: 0.5em 10px; color: #555; }}
        </style>
    </head>
    <body>
        <div style="text-align: center; margin-bottom: 50px;">
            <h1>GoNow Notification & Email System Manual</h1>
            <h3>The Comprehensive Implementation Guide</h3>
            <p>February 2026</p>
        </div>
        {html_content}
    </body>
    </html>
    """
    
    # Write PDF
    with open(output_pdf, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(full_html, dest=pdf_file)
    
    if pisa_status.err:
        print("Error generating PDF")
    else:
        print("PDF generated successfully.")

if __name__ == "__main__":
    convert_md_to_pdf(
        r"c:\Users\Lenovo\.gemini\antigravity\brain\bc3ceac7-23f0-4f65-9027-a15130e01e01\GoNow_Notification_System_Manual.md",
        r"c:\Users\Lenovo\agent\GoNow_Notification_System_Manual.pdf"
    )
