import pandas as pd
import os

# 1. CRM Data Scheme (Marketing & Lifecycle Focused)
# We separate this into two tabs: 'Customer CRM' and 'Seller CRM' for clarity.

customer_crm_fields = [
    {"Category": "Identity", "Field Name": "User ID", "Data Type": "UID", "Example": "usr_12345", "Purpose": "Unique System ID"},
    {"Category": "Identity", "Field Name": "Full Name", "Data Type": "String", "Example": "Sarah Jones", "Purpose": "Personalization"},
    {"Category": "Identity", "Field Name": "Email Address", "Data Type": "Email", "Example": "sarah.j@example.com", "Purpose": "Communication Channel"},
    {"Category": "Identity", "Field Name": "Phone Number", "Data Type": "String", "Example": "+250 788...", "Purpose": "SMS/Urgent Notifications"},
    
    {"Category": "Segmentation", "Field Name": "City / Location", "Data Type": "String", "Example": "Kigali", "Purpose": "Geo-targeting Deals"},
    {"Category": "Segmentation", "Field Name": "Preferred Categories", "Data Type": "List", "Example": "['Beauty', 'Wellness']", "Purpose": "Interest-based Content"},
    {"Category": "Segmentation", "Field Name": "Device Type", "Data Type": "String", "Example": "Android", "Purpose": "Platform optimization"},
    
    {"Category": "Lifecycle Status", "Field Name": "Account Status", "Data Type": "Enum", "Example": "Active", "Purpose": "Active / Inactive / Banned"},
    {"Category": "Lifecycle Status", "Field Name": "Onboarding Stage", "Data Type": "Integer", "Example": "3", "Purpose": "Targeting Drip Campaigns (0-4)"},
    {"Category": "Lifecycle Status", "Field Name": "Last App Open", "Data Type": "Date", "Example": "2026-02-14", "Purpose": "Re-engagement Triggers"},
    
    {"Category": "Engagement", "Field Name": "Total Bookings", "Data Type": "Integer", "Example": "5", "Purpose": "Loyalty Rewards"},
    {"Category": "Engagement", "Field Name": "Last Purchase Date", "Data Type": "Date", "Example": "2026-02-10", "Purpose": "Recency Frequency Analysis"},
    {"Category": "Engagement", "Field Name": "Push Notification Permission", "Data Type": "Boolean", "Example": "TRUE", "Purpose": "Channel Availability"},
]

seller_crm_fields = [
    {"Category": "Identity", "Field Name": "Vendor ID", "Data Type": "UID", "Example": "vnd_98765", "Purpose": "Unique System ID"},
    {"Category": "Identity", "Field Name": "Business Name", "Data Type": "String", "Example": "Glow Spa Kigali", "Purpose": "Display Name"},
    {"Category": "Identity", "Field Name": "Owner Name", "Data Type": "String", "Example": "Martin L.", "Purpose": "Relationship Management"},
    {"Category": "Identity", "Field Name": "Contact Email", "Data Type": "Email", "Example": "info@glowspa.rw", "Purpose": "Business Comms"},
    
    {"Category": "Business Profile", "Field Name": "Category", "Data Type": "String", "Example": "Wellness", "Purpose": "Search Categorization"},
    {"Category": "Business Profile", "Field Name": "Operating Hours", "Data Type": "JSON", "Example": "{Mon-Fri: 9-5}", "Purpose": "Booking Availability"},
    {"Category": "Business Profile", "Field Name": "Verification Docs", "Data Type": "Boolean", "Example": "TRUE", "Purpose": "Trust & Safety"},
    
    {"Category": "Performance", "Field Name": "Active Deals", "Data Type": "Integer", "Example": "2", "Purpose": "Inventory Health"},
    {"Category": "Performance", "Field Name": "Total Revenue", "Data Type": "Currency", "Example": "500,000 RWF", "Purpose": "Value Tiering"},
    {"Category": "Performance", "Field Name": "Rating Score", "Data Type": "Decimal", "Example": "4.8", "Purpose": "Quality Control"},
]

# 2. Action Plan (Implementation Roadmap)
# Detailed steps to implement the notification logic and backend integration.

action_plan = [
    {"Phase": "Phase 1: Foundation", "Week": "Week 1", "Action Item": "Admin Panel Access & Training", "Responsible": "Meka / Martin", "Status": "Pending", "Notes": "Need 'Super User' credentials to configure email tools."},
    {"Phase": "Phase 1: Foundation", "Week": "Week 1", "Action Item": "Validate CRM Field Mapping", "Responsible": "Celestin", "Status": "In Progress", "Notes": "Confirm backend API returns all 'Segmentation' fields listed in the CRM tab."},
    {"Phase": "Phase 1: Foundation", "Week": "Week 1", "Action Item": "Update FCM Config", "Responsible": "Dev Team", "Status": "Ready", "Notes": "Align Push Topics with Frontend Categories (Beauty, Wellness, etc.)."},

    {"Phase": "Phase 2: Content Setup", "Week": "Week 2", "Action Item": "Upload Email Templates", "Responsible": "Celestin", "Status": "Ready", "Notes": "Upload the 22 HTML templates to Mailtrap/System."},
    {"Phase": "Phase 2: Content Setup", "Week": "Week 2", "Action Item": "Configure Email Renderer", "Responsible": "Celestin", "Status": "Pending", "Notes": "Implement the Python script to auto-inject Headers/Footers."},
    {"Phase": "Phase 2: Content Setup", "Week": "Week 2", "Action Item": "Define Trigger Logic", "Responsible": "Celestin", "Status": "In Progress", "Notes": "Map 'Welcome' email to 'Signup' event, etc."},

    {"Phase": "Phase 3: Automation", "Week": "Week 3", "Action Item": "Setup Customer 30-Day Drip", "Responsible": "Celestin", "Status": "Pending", "Notes": "Configure Cron jobs for Day 0, 2, 6, 14 notifications."},
    {"Phase": "Phase 3: Automation", "Week": "Week 3", "Action Item": "Setup Seller Nurture Flow", "Responsible": "Celestin", "Status": "Pending", "Notes": "Configure 'Lead' to 'Active' conversion emails."},
    
    {"Phase": "Phase 4: Launch", "Week": "Week 4", "Action Item": "End-to-End Testing", "Responsible": "QA / Celestin", "Status": "Pending", "Notes": "Verify User Sign Up triggers the correct Welcome email."},
    {"Phase": "Phase 4: Launch", "Week": "Week 4", "Action Item": "Go Live Monitoring", "Responsible": "All", "Status": "Pending", "Notes": "Monitor open rates and deliverability."},
]

# ... (Data definitions remain the same) ...

# Create DataFrames
df_customer = pd.DataFrame(customer_crm_fields)
df_seller = pd.DataFrame(seller_crm_fields)
df_action = pd.DataFrame(action_plan)

output_path = r'c:\Users\Lenovo\agent\GoNow_Implementation_Plan.xlsx'

# Write to Excel using openpyxl
try:
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        df_customer.to_excel(writer, sheet_name='Customer Data Scheme', index=False)
        df_seller.to_excel(writer, sheet_name='Seller Data Scheme', index=False)
        df_action.to_excel(writer, sheet_name='Action Plan', index=False)
        
        # Access the workbook and sheets for formatting
        workbook = writer.book
        
        # Simple formatting using openpyxl directly
        from openpyxl.styles import Font, PatternFill, Border, Side
        
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

        for sheet_name in ['Customer Data Scheme', 'Seller Data Scheme', 'Action Plan']:
            worksheet = writer.sheets[sheet_name]
            
            # Iterate over columns to set width and header style
            for column_cells in worksheet.columns:
                length = max(len(str(cell.value)) for cell in column_cells)
                worksheet.column_dimensions[column_cells[0].column_letter].width = length + 5
                
                # Header formatting
                cell = column_cells[0]
                cell.font = header_font
                cell.fill = header_fill
                cell.border = thin_border
                
            # Add borders to all cells
            for row in worksheet.iter_rows():
                for cell in row:
                    cell.border = thin_border

    print(f"Excel file created at: {output_path}")

except ModuleNotFoundError:
    print("Error: openpyxl not found. Falling back to CSVs.")
    df_customer.to_csv(r'c:\Users\Lenovo\agent\GoNow_Customer_Scheme.csv', index=False)
    df_seller.to_csv(r'c:\Users\Lenovo\agent\GoNow_Seller_Scheme.csv', index=False)
    df_action.to_csv(r'c:\Users\Lenovo\agent\GoNow_Action_Plan.csv', index=False)
    print("Created CSV files instead due to missing Excel libraries.")

