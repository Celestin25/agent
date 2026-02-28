import pandas as pd
import os

# Data Definitions (Same as before)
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

# Create DataFrames
df_customer = pd.DataFrame(customer_crm_fields)
df_seller = pd.DataFrame(seller_crm_fields)
df_action = pd.DataFrame(action_plan)

# Export to CSVs
df_customer.to_csv(r'c:\Users\Lenovo\agent\GoNow_Customer_Scheme.csv', index=False)
df_seller.to_csv(r'c:\Users\Lenovo\agent\GoNow_Seller_Scheme.csv', index=False)
df_action.to_csv(r'c:\Users\Lenovo\agent\GoNow_Action_Plan.csv', index=False)

print("CSV files created successfully.")
