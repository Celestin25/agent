import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

from openpyxl.worksheet.datavalidation import DataValidation

output_path = r'c:\Users\Lenovo\agent\GoNow_Plan_Final_v7.xlsx'

# Initialize Workbook Globally
wb = Workbook()

# Define Styles
header_fill = PatternFill(start_color="00FFFF", end_color="00FFFF", fill_type="solid") # Cyan
header_font = Font(bold=True, color="000000")
thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

# Colors Map
color_map = {
    # Strategy Categories
    "IDENTITY": "E0E0E0",     # Grey
    "SEGMENT": "FFCC99",      # Light Orange
    "LIFECYCLE": "CCFFCC",    # Light Green
    "WALLET": "FFCCCC",       # Light Red/Pink
    "BEHAVIOR": "CCCCFF",     # Light Blue
    "BIZ PROFILE": "FFFFCC",  # Light Yellow
    "COMPLIANCE": "FFCCFF",   # Light Purple
    "CAPACITY": "CCFFFF",     # Light Cyan
    "PERFORMANCE": "E6E6FA",  # Lavender

    # Customer Tables
    "Users": "E0E0E0",            # Grey
    "User_Preferences": "FFCC99", # Orange
    "User_Analytics": "CCFFCC",   # Green
    "Wishlist": "E6E6FA",         # Lavender
    
    # Seller Tables
    "Vendors": "E0E0E0",          # Grey
    "Vendor_Compliance": "FFCCCC",# Red/Pink
    "Products": "CCFFFF",         # Cyan
    "Vendor_Settings": "FFFFCC",  # Yellow
    
    # Email/Notification Categories
    "NURTURE": "CCFFCC",       # Green
    "SALES": "FFCC99",         # Orange
    "TRANSACTIONAL": "E0E0E0", # Grey
    "PUSH": "FFCC99",          # Light Orange
    "IN-APP": "CCCCFF",        # Light Blue
    "SMS": "FFFFCC",           # Light Yellow
    
    # Automation Categories
    "EVENT_LISTENER": "CCFFCC", # Green
    "CRON_JOB": "FFCCCC",       # Red/Pink
    "API_CONFIG": "E0E0E0",     # Grey
}

green_fill = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
yellow_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")

def style_sheet(ws, data, is_action_plan=False):
    # Write Data
    for row in data:
        ws.append(row)

    # Apply Formatting
    for row_idx, row in enumerate(ws.iter_rows(), start=1):
        for cell in row:
            cell.border = thin_border
            cell.alignment = Alignment(vertical='center', wrap_text=True)
            
            # Header Row
            if row_idx == 1:
                cell.fill = header_fill
                cell.font = header_font
                continue
            
            # Action Plan Logic
            if is_action_plan and cell.column == 1:
                if cell.value == "READY":
                    cell.fill = green_fill
                elif cell.value == "PENDING":
                    cell.fill = yellow_fill
            
            # Category/Table Coloring (Column A)
            if not is_action_plan and cell.column == 1:
                try:
                    val = str(cell.value)
                    if val in color_map:
                        color_code = color_map[val]
                        cell.fill = PatternFill(start_color=color_code, end_color=color_code, fill_type="solid")
                except:
                    pass

    # Column Widths
    if is_action_plan:
        ws.column_dimensions['A'].width = 15
        ws.column_dimensions['B'].width = 30
        ws.column_dimensions['C'].width = 25
        ws.column_dimensions['D'].width = 15
        ws.column_dimensions['E'].width = 15
        ws.column_dimensions['F'].width = 40
    else:
        ws.column_dimensions['A'].width = 25 # Category/Table
        ws.column_dimensions['B'].width = 25 # Field Name
        ws.column_dimensions['C'].width = 25 # Type/Subject
        ws.column_dimensions['D'].width = 30 # Example/Key/Trigger
        ws.column_dimensions['E'].width = 50 # Purpose/Description/Goal

# --- 1. Define Data ---

# Action Plan (Detailed Checklist)
action_plan_data = [
    ["Phase", "Task Name", "Reference Sheet", "Owner", "Priority", "Status", "Notes"],
    
    # Phase 1: Database Foundation
    ["1. Database", "Create Table: Users", "Users", "Backend", "High", "Not Started", "Auth Dependency"],
    ["1. Database", "Create Table: User_Preferences", "User_Preferences", "Backend", "High", "Not Started", "Onboarding"],
    ["1. Database", "Create Table: Vendors", "Vendors", "Backend", "High", "Not Started", "Seller Portal"],
    ["1. Database", "Create Table: Products", "Products", "Backend", "High", "Not Started", "Catalog"],
    ["1. Database", "Create Table: Vendor_Compliance", "Vendor_Compliance", "Backend", "High", "Not Started", "Verification"],
    ["1. Database", "Create Table: Vendor_Settings", "Vendor_Settings", "Backend", "Medium", "Not Started", "Ops Control"],
    ["1. Database", "Create Table: User_Analytics", "User_Analytics", "Backend", "Medium", "Not Started", "For LTV Calc"],
    ["1. Database", "Create Table: Wishlist", "Wishlist", "Backend", "Low", "Not Started", "Feature"],
    
    # Phase 2: Content Assets
    ["2. Content", "Upload Email: Welcome", "Email Templates", "Celestin", "High", "Not Started", "Source: customer_welcome.html"],
    ["2. Content", "Upload Email: Education", "Email Templates", "Celestin", "Medium", "Not Started", "Source: customer_education.html"],
    ["2. Content", "Upload Email: Social Proof", "Email Templates", "Celestin", "Medium", "Not Started", "Source: customer_social_proof.html"],
    ["2. Content", "Upload Email: Habit Builder", "Email Templates", "Celestin", "Low", "Not Started", "Source: customer_habit_builder.html"],
    ["2. Content", "Upload Email: Seller Intro", "Email Templates", "Celestin", "High", "Not Started", "Source: seller_intro.html"],
    ["2. Content", "Upload Email: Seller Problem/Opp", "Email Templates", "Celestin", "Medium", "Not Started", "Source: seller_problem_opp.html"],
    ["2. Content", "Configure Push: Urgent Deal", "Notification Copy", "Celestin", "High", "Not Started", "Setup in FCM Console"],
    ["2. Content", "Configure Push: Cart Abandon", "Notification Copy", "Celestin", "High", "Not Started", "Setup in FCM Console"],
    ["2. Content", "Configure SMS: Vendor Alert", "Notification Copy", "Celestin", "Medium", "Not Started", "Twilio/Gateway"],

    # Phase 3: Automation Logic
    ["3. Automation", "Setup Listener: User.Created", "Automation Setup", "Backend", "High", "Not Started", "Triggers Welcome Flow"],
    ["3. Automation", "Setup Listener: Vendor.Created", "Automation Setup", "Backend", "High", "Not Started", "Triggers Seller Flow"],
    ["3. Automation", "Setup Listener: Order.Created", "Automation Setup", "Backend", "High", "Not Started", "Transactional Emails"],
    ["3. Automation", "Setup Cron: Cart Monitor (15m)", "Automation Setup", "Backend", "High", "Not Started", "Checks for abandoned carts"],
    ["3. Automation", "Setup Cron: Nurture Job (Daily)", "Automation Setup", "Backend", "Medium", "Not Started", "Sends Day 2/6/14 emails"],
    ["3. Automation", "Setup Cron: Compliance Check", "Automation Setup", "Backend", "Medium", "Not Started", "Daily License Check"],
    ["3. Automation", "Config: FCM Topics", "Automation Setup", "Backend", "Medium", "Not Started", "Deals Categories"],
    
    # Phase 4: Launch & Testing
    ["4. Launch", "Integration Test: Signup Flow", "Campaign Flows", "QA", "High", "Not Started", "Verify Email + Push"],
    ["4. Launch", "Integration Test: Seller Onboarding", "Campaign Flows", "QA", "High", "Not Started", "Verify Compliance Check"],
    ["4. Launch", "Integration Test: Booking Flow", "Campaign Flows", "QA", "High", "Not Started", "End-to-End"],
    ["4. Launch", "Load Test: Notification Burst", "Automation Setup", "DevOps", "Low", "Not Started", "Ensure delivery speed"],
    ["4. Launch", "UAT: Admin Panel", "Schema", "Product", "Medium", "Not Started", "Verify Data Visibility"],
]
# ... (rest of code) ...
# 4. Action Plan
ws_action = wb.create_sheet("Action Plan")
style_sheet(ws_action, action_plan_data, is_action_plan=True)

# Add Dropdowns for Status and Priority
# Priority Column is E (5), Status Column is F (6)
# Rows start from 2 to len(action_plan_data) + 1

# Priority Dropdown
dv_priority = DataValidation(type="list", formula1='"High,Medium,Low"', allow_blank=True)
dv_priority.error ='Your entry is not in the list'
dv_priority.errorTitle = 'Invalid Entry'
ws_action.add_data_validation(dv_priority)
dv_priority.add(f"E2:E{len(action_plan_data)+1}")

# Status Dropdown
dv_status = DataValidation(type="list", formula1='"Not Started,In Progress,Done,Blocked"', allow_blank=True)
dv_status.error ='Your entry is not in the list'
dv_status.errorTitle = 'Invalid Entry'
ws_action.add_data_validation(dv_status)
dv_status.add(f"F2:F{len(action_plan_data)+1}")


# Strategy Views
customer_strategy_data = [
    ["Category", "Field Name", "Data Type", "Example", "Purpose (Strategy)"],
    ["IDENTITY", "User ID", "UID", "usr_12345", "System Key"],
    ["IDENTITY", "Email", "String", "sarah@gmail.com", "Login & Communication"],
    ["IDENTITY", "Phone", "String", "+250...", "SMS/Urgent Notifications"],
    ["SEGMENT", "Primary City", "String", "Kigali", "Geo-Targeting"],
    ["SEGMENT", "Preferences", "Multi-select", "['Spa', 'Food']", "Interest-based Content"],
    ["SEGMENT", "Price Sensitivity", "Enum", "Budget / Luxury", "Targeting High-Value Deals"],
    ["SEGMENT", "Last Minute Pref", "Boolean", "TRUE", "Push Notification Trigger"],
    ["LIFECYCLE", "Account Status", "Enum", "Active", "Churn Prevention"],
    ["LIFECYCLE", "Churn Risk Score", "0-100", "75", "Proactive Retention"],
    ["LIFECYCLE", "Engagement Score", "0-100", "40", "VIP Tiering"],
    ["WALLET", "Credit Balance", "Decimal", "15000", "Burn-down Campaigns"],
    ["WALLET", "Lifetime GMV", "Decimal", "450000", "LTV Analysis"],
    ["BEHAVIOR", "Last App Open", "Date", "2026-02-14", "Re-engagement Trigger"],
    ["BEHAVIOR", "Cart Abandon Rate", "%", "20%", "Recovery Emails"],
]

seller_strategy_data = [
    ["Category", "Field Name", "Data Type", "Example", "Purpose (Strategy)"],
    ["BIZ PROFILE", "Business Name", "String", "Glow Spa", "Display Name"],
    ["BIZ PROFILE", "Business Type", "Enum", "Wellness", "Categorization"],
    ["BIZ PROFILE", "Owner Name", "String", "Martin L.", "Relationship Mgmt"],
    ["BIZ PROFILE", "Contact Phone", "String", "+250...", "Urgent Ops"],
    ["COMPLIANCE", "License On File", "Boolean", "TRUE", "Trust & Safety (Verification)"],
    ["COMPLIANCE", "Insurance On File", "Boolean", "TRUE", "Liability Protection"],
    ["COMPLIANCE", "Tax ID", "Encrypted", "*****", "Financial Compliance"],
    ["CAPACITY", "Max Daily Cap", "Integer", "10", "Inventory Limits"],
    ["CAPACITY", "Auto-Pricing", "Boolean", "FALSE", "Yield Management"],
    ["CAPACITY", "No-Show Rate", "%", "5%", "Risk Assessment"],
    ["PERFORMANCE", "Total Revenue", "Currency", "500,000 RWF", "Value Tiering"],
    ["PERFORMANCE", "Conversion Rate", "%", "15%", "Quality Score"],
    ["PERFORMANCE", "Views Last 30d", "Integer", "1200", "Demand Signal"],
]

# Schema Views
customer_schema_data = [
    ["Table", "Field Name", "Data Type", "Key", "Description / Logic"],
    ["Users", "User_ID", "UUID", "PK", "Unique System ID"],
    ["Users", "Email", "String", "Unique", "Login & Communication"],
    ["Users", "Password_Hash", "String", "-", "Security"],
    ["Users", "Full_Name", "String", "-", "Personalization"],
    ["Users", "Role", "Enum", "-", "'Buyer', 'Seller', 'Admin'"],
    ["Users", "Phone_Number", "String", "-", "SMS Notifications"],
    ["Users", "Profile_Image", "URL", "-", "Avatar"],
    ["Users", "Created_At", "Timestamp", "-", "Member Since"],
    ["Users", "Status", "Enum", "-", "'Active', 'Banned', 'Pending'"],
    ["User_Preferences", "Pref_ID", "UUID", "PK", ""],
    ["User_Preferences", "User_ID", "UUID", "FK", "Link to Users Table"],
    ["User_Preferences", "Interest_Categories", "JSON/Array", "-", "['Beauty', 'Wellness', 'Food'] (PDF)"],
    ["User_Preferences", "Price_Sensitivity", "Enum", "-", "'Budget', 'Standard', 'Luxury' (PDF)"],
    ["User_Preferences", "Last_Minute_Pref", "Boolean", "-", "True = Send urgent deals (PDF)"],
    ["User_Preferences", "City_Location", "String", "-", "Geo-Targeting"],
    ["User_Analytics", "Analytics_ID", "UUID", "PK", ""],
    ["User_Analytics", "User_ID", "UUID", "FK", "Link to Users Table"],
    ["User_Analytics", "Lifetime_GMV", "Decimal", "-", "Total Spend (LTV)"],
    ["User_Analytics", "Engagement_Score", "Integer", "-", "0-100 Calc based on opens/clicks (PDF)"],
    ["User_Analytics", "Churn_Risk_Score", "Integer", "-", "0-100 Prob. of leaving (PDF)"],
    ["User_Analytics", "Last_Active_Date", "Timestamp", "-", "For Retention Campaigns"],
    ["Wishlist", "Wishlist_ID", "UUID", "PK", ""],
    ["Wishlist", "User_ID", "UUID", "FK", ""],
    ["Wishlist", "Product_ID", "UUID", "FK", "Link to Deal"],
    ["Wishlist", "Added_At", "Timestamp", "-", ""],
]

seller_schema_data = [
    ["Table", "Field Name", "Data Type", "Key", "Description / Logic"],
    ["Vendors", "Vendor_ID", "UUID", "PK", "Unique Vendor ID"],
    ["Vendors", "User_ID", "UUID", "FK", "Link to Admin User Account"],
    ["Vendors", "Store_Name", "String", "-", "Business Public Name"],
    ["Vendors", "Address", "String", "-", "Physical Location"],
    ["Vendors", "TIN", "String", "-", "Tax Identification Number"],
    ["Vendors", "Bank_Account", "Encrypted", "-", "Payout Details"],
    ["Vendors", "Verification_Status", "Enum", "-", "'Pending', 'Verified', 'Rejected'"],
    ["Vendor_Compliance", "Compliance_ID", "UUID", "PK", ""],
    ["Vendor_Compliance", "Vendor_ID", "UUID", "FK", ""],
    ["Vendor_Compliance", "License_Doc_URL", "URL", "-", "Business License File"],
    ["Vendor_Compliance", "Insurance_Doc_URL", "URL", "-", "Liability Insurance File"],
    ["Vendor_Compliance", "Terms_Agreed", "Boolean", "-", "Legal Consent"],
    ["Vendor_Compliance", "Verified_At", "Timestamp", "-", ""],
    ["Products", "Product_ID", "UUID", "PK", ""],
    ["Products", "Vendor_ID", "UUID", "FK", "Owner of the Deal"],
    ["Products", "Name", "String", "-", "Deal Title"],
    ["Products", "Category", "String", "-", "Search Tag"],
    ["Products", "Price", "Decimal", "-", "Original Price"],
    ["Products", "Discount_Price", "Decimal", "-", "GoNow Price"],
    ["Products", "Quantity", "Integer", "-", "Available Inventory"],
    ["Vendor_Settings", "Setting_ID", "UUID", "PK", ""],
    ["Vendor_Settings", "Vendor_ID", "UUID", "FK", ""],
    ["Vendor_Settings", "Auto_Pricing_Enabled", "Boolean", "-", "Allow dynamic pricing (PDF)"],
    ["Vendor_Settings", "Max_Daily_Capacity", "Integer", "-", "Ops Limit (PDF)"],
]

# Email Templates
email_templates_data = [
    ["Category", "Template Name", "Subject / Topic", "Audience", "Trigger", "Goal"],
    ["NURTURE", "customer_welcome.html", "Welcome to GoNow!", "New User", "Day 0 (Signup)", "Trust & Brand Promise"],
    ["NURTURE", "customer_education.html", "How to find best deals", "New User", "Day 2", "Education & Value Prop"],
    ["NURTURE", "customer_social_proof.html", "See what others booked", "Active User", "Day 6", "Validation & FOMO"],
    ["NURTURE", "customer_habit_builder.html", "Weekly Deals Drop", "All Users", "Day 14 (Recurring)", "Retention Habit"],
    ["SALES", "seller_intro.html", "Welcome Partner", "New Seller", "Sign-up", "Activation"],
    ["SALES", "seller_problem_opp.html", "Don't lose revenue", "Stagnant Seller", "Day 3 (No listing)", "Agitation (Loss Aversion)"],
    ["TRANSACTIONAL", "receipt.html", "Your Order #123", "Buyer", "Purchase", "Confirmation"],
    ["TRANSACTIONAL", "password_reset.html", "Reset Password", "All", "User Request", "Security"],
]

# Notification Content (Push/SMS/In-App)
notification_content_data = [
    ["Channel", "Scenario / Trigger", "Title (Header)", "Body Copy (Message)", "Deep Link / Action"],
    ["PUSH", "Urgent Deal (Geo-Fence)", "⚡ 50% Off Nearby!", "The Glow Spa just dropped prices for the next hour. Book now!", "app://deal/{id}"],
    ["PUSH", "Cart Abandon (15m)", "Items Waiting...", "Your wellness break is just one tap away. Complete booking?", "app://cart"],
    ["PUSH", "Booking Confirmed", "You're All Set!", "Your appointment at {business} is confirmed for {time}.", "app://booking/{id}"],
    ["IN-APP (MODAL)", "Permission Request", "Enable Notifications?", "Don't miss out on flash deals near you.", "Action: System Prompt"],
    ["IN-APP (BANNER)", "Profile Incomplete", "Setup Profile", "Add your preferences to get better deal recommendations.", "app://profile/edit"],
    ["IN-APP (BADGE)", "New Deal Drop", "Red Dot (Tab)", "Indicates new items in 'Deals' tab.", "app://deals"],
    ["IN-APP (CHAT)", "Vendor Reply", "New Message", "Vendor: 'Yes, we are open until 9pm.'", "app://chat/{id}"],
    ["SMS", "Last Minute (User Opt-in)", "GoNow Alert:", "Flash Deal: Massage for $20 at {Link}. Expires in 30m.", "https://gonow.app/..."],
    ["SMS", "Vendor Alert", "GoNow Biz:", "You have a new booking request! Reply YES to confirm.", "Action: Reply"],
]

# Campaign Flows (Logic)
campaign_flows_data = [
    ["Flow Name", "Step", "Channel", "Action / Node", "Timing", "Logic / Rules"],
    
    # User Nurture Flow
    ["User Onboarding", "1. Start", "System", "User Creates Account", "Instant", "Entry Trigger"],
    ["User Onboarding", "2. Email", "Email", "Send 'customer_welcome.html'", "Immediate", "Priority: High"],
    ["User Onboarding", "3. Push", "Push", "Send 'Enable Notifications?'", "Day 1", "If Permission = False"],
    ["User Onboarding", "4. Wait", "-", "Wait 2 Days", "48 Hours", "Gap"],
    ["User Onboarding", "5. Check", "System", "Has Booked?", "Decision", "If YES -> Move to 'Active' Flow"],
    ["User Onboarding", "6. Email", "Email", "Send 'customer_education.html'", "If NO Booking", "Goal: First Purchase"],
    
    # Cart Abandonment Flow
    ["Cart Recovery", "1. Start", "System", "Item added to Cart", "Instant", "Monitor Time"],
    ["Cart Recovery", "2. Wait", "-", "Wait 15 Minutes", "15 Mins", "Allow Organic Checkout"],
    ["Cart Recovery", "3. Check", "System", "Checkout Complete?", "Decision", "If YES -> Stop"],
    ["Cart Recovery", "4. Push", "Push", "Send 'Items Waiting...'", "If NO Checkout", "Deep Link to Cart"],
    ["Cart Recovery", "5. Email", "Email", "Send 'cart_recovery.html'", "1 Hour Later", "Backup Channel"],

    # Seller Acquisition
    ["Seller Activation", "1. Start", "System", "Vendor Signup", "Instant", "Entry Trigger"],
    ["Seller Activation", "2. Email", "Email", "Send 'seller_intro.html'", "Immediate", "Welcome"],
    ["Seller Activation", "3. Check", "System", "Listing Created?", "Day 3", "Check Database"],
    ["Seller Activation", "4. SMS", "SMS", "Send 'Vendor Alert'", "If NO Listing", "High Urgency Nudge"],
]

# Automation Setup (Technical)
automation_setup_data = [
    ["Type", "Automation Name", "Trigger / Schedule", "Action / Logic", "Technical Requirement"],
    
    # Event Listeners
    ["EVENT_LISTENER", "Onboarding Trigger", "Event: User.Created", "Start 'User Onboarding' Flow", "Webhook or Pub/Sub"],
    ["EVENT_LISTENER", "Purchase Trigger", "Event: Order.Created", "Send Receipt + Update LTV", "Webhook"],
    ["EVENT_LISTENER", "Vendor Signup", "Event: Vendor.Created", "Start 'Seller Activation' Flow", "Webhook"],
    
    # Cron Jobs
    ["CRON_JOB", "Cart Abandon Monitor", "Every 15 Minutes", "Query Carts updated < 15m ago", "Background Worker / Celery"],
    ["CRON_JOB", "Daily Nurture Job", "Daily @ 09:00 Local", "Query Users in Onboarding Phase", "Batch Processor"],
    ["CRON_JOB", "Seller Compliance Check", "Daily @ 08:00", "Check expired licenses", "Batch Processor"],
    
    # API / Configs
    ["API_CONFIG", "FCM Topics", "On App Launch", "Subscribe user to 'deals_{category}'", "Frontend SDK Implementation"],
    ["API_CONFIG", "Deep Links", "On Push Click", "Route to app://deal/{id}", "Deep Linking Config (iOS/Android)"],
]

# Messaging Logic & Timing (The Master Matrix)
messaging_logic_data = [
    ["Message Name / ID", "Channel", "Trigger Event", "Timing / Delay", "Audience Condition", "Suppression Logic", "Priority"],
    
    # Onboarding (Nurture)
    ["Welcome Email", "Email", "User.Signup", "Immediate (T+0)", "All New Users", "None", "High"],
    ["Edu: How to Find Deals", "Email", "User.Signup", "T+2 Days", "Has NOT Booked", "If Booking > 0", "Medium"],
    ["Banner: Complete Profile", "In-App Banner", "User.Session.Start", "Persistent", "Profile % < 100", "If Profile Complete", "Low"],
    
    # Cart Abandonment
    ["Cart Abandon Push", "Push", "Cart.Updated", "T+15 Mins", "Cart Total > $0", "If Checkout Complete", "High"],
    ["Badge: Cart Item", "In-App Badge", "Cart.Updated", "Persistent", "Cart Count > 0", "If Cart Empty", "Medium"],
    
    # Seller Activation
    ["Seller Welcome", "Email", "Vendor.Signup", "Immediate", "New Vendors", "None", "High"],
    ["Chat: Support Intro", "In-App Chat", "Vendor.Signup", "T+1 Hour", "New Vendors", "None", "Medium"],
    
    # Transactional
    ["Order Receipt", "Email", "Order.Created", "Immediate", "Buyer", "None", "Critical"],
    ["Badge: Orders Tab", "In-App Badge", "Order.Status.Change", "Persistent", "Unread Update", "If Tab Opened", "Low"],
]

# --- 1. Define Data ---

# --- 3. Create Sheets ---

# 1. Strategy Sheets (Business View)
ws1 = wb.active
ws1.title = "Customer Strategy"
style_sheet(ws1, customer_strategy_data)

ws2 = wb.create_sheet("Seller Strategy")
style_sheet(ws2, seller_strategy_data)

# 2. Individual Database Table Sheets
def create_table_sheets(schema_data):
    header = schema_data[0] # ["Table", "Field Name", "Data Type", "Key", "Description"]
    rows = schema_data[1:]
    
    # Group by Table Name
    tables = {}
    for row in rows:
        table_name = row[0]
        if table_name not in tables:
            tables[table_name] = []
        tables[table_name].append(row)
    
    # Create a Sheet for each Table
    for table_name, table_rows in tables.items():
        ws = wb.create_sheet(table_name)
        sheet_data = [header] + table_rows
        style_sheet(ws, sheet_data)

create_table_sheets(customer_schema_data)
create_table_sheets(seller_schema_data)

# 3. Content & Logic Sheets
ws_emails = wb.create_sheet("Email Templates")
style_sheet(ws_emails, email_templates_data)

ws_notifs = wb.create_sheet("Notification Copy")
style_sheet(ws_notifs, notification_content_data)

ws_flows = wb.create_sheet("Campaign Flows")
style_sheet(ws_flows, campaign_flows_data)

ws_auto = wb.create_sheet("Automation Setup")
style_sheet(ws_auto, automation_setup_data)

ws_logic = wb.create_sheet("Messaging Logic & Timing")
style_sheet(ws_logic, messaging_logic_data)

# 4. Action Plan
ws_action = wb.create_sheet("Action Plan")
style_sheet(ws_action, action_plan_data, is_action_plan=True)

# Save
try:
    wb.save(output_path)
    print(f"Successfully created Complete GoNow Plan at: {output_path}")
except PermissionError:
    print(f"ERROR: Could not save to {output_path}. Please close the file.")
