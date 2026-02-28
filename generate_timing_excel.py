import pandas as pd
import os
from openpyxl.styles import Font, PatternFill, Border, Side

# Define the data based on the timing_sheet.md content
seller_phase1_data = [
    {"Week": 1, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Meet GoNow: The marketplace built for last-minute revenue", "Purpose": "Introduce platform"},
    {"Week": 1, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Empty chairs are costing you money.", "Purpose": "Problem Agitation"},
    {"Week": 2, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Post a deal. Fill capacity. Get paid.", "Purpose": "How It Works"},
    {"Week": 2, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "What if every slow Tuesday was booked?", "Purpose": "Social Proof Vision"},
    {"Week": 3, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Why we built GoNow for local businesses", "Purpose": "Founder Story"},
    {"Week": 3, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Founding Seller spots are almost full", "Purpose": "Scarcity"},
    {"Week": 4, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Your questions answered about GoNow", "Purpose": "FAQ / Objection Handling"},
    {"Week": 4, "Day": "-", "Channel": "Email", "Type": "Marketing", "Trigger": "Manual/Scheduled", "Subject": "Launching soon. Are you in?", "Purpose": "Countdown"},
]

seller_phase2_data = [
    {"Day": 1, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_signup_incomplete_1d", "Subject": "You’re one step away from unlocking new revenue", "Purpose": "Friendly Reminder"},
    {"Day": 3, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_signup_incomplete_3d", "Subject": "Every day you wait = missed bookings", "Purpose": "Lost Revenue Reminder"},
    {"Day": 5, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_signup_incomplete_5d", "Subject": "Businesses like yours are getting ready to launch", "Purpose": "Social Proof"},
    {"Day": 7, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_signup_incomplete_7d", "Subject": "Complete your profile by Friday & get featured", "Purpose": "Incentive"},
    {"Day": 10, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_signup_incomplete_10d", "Subject": "Need help? We’ll set it up for you.", "Purpose": "Support Offer"},
    {"Day": 14, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_signup_incomplete_14d", "Subject": "Should we save your spot?", "Purpose": "Final Reminder"},
]

seller_phase3_data = [
    {"Day": 1, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_1d", "Subject": "Let’s post your first deal today", "Purpose": "Immediate Activation"},
    {"Day": 2, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_2d", "Subject": "What makes a high-performing deal?", "Purpose": "Education"},
    {"Day": 4, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_4d", "Subject": "This spa filled 14 empty slots in 3 days", "Purpose": "Case Study"},
    {"Day": 6, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_6d", "Subject": "Here’s when customers are searching", "Purpose": "Data-Driven Insight"},
    {"Day": 7, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_7d", "Subject": "Post by Sunday & we’ll boost it for free", "Purpose": "Incentive"},
    {"Day": 10, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_10d", "Subject": "Customers are browsing now", "Purpose": "Scarcity"},
    {"Day": 14, "Channel": "Email", "Type": "Transactional", "Trigger": "seller_no_deal_14d", "Subject": "Do you want revenue or visibility?", "Purpose": "Escalation"},
]

buyer_data = [
    {"Phase": "Pre-Launch", "Day": 0, "Channel": "Email/Push", "Type": "Onboarding", "Trigger": "user_signup_day_0", "Subject": "You’re on the list 🎉 / Welcome to GoNow 🎉", "Purpose": "Welcome", "FCM ID": "NUR-01"},
    {"Phase": "Pre-Launch", "Day": 2, "Channel": "Email/Push", "Type": "Onboarding", "Trigger": "user_signup_day_2", "Subject": "How GoNow helps you snag last-minute deals / Why GoNow? 💡", "Purpose": "Value Education", "FCM ID": "NUR-02"},
    {"Phase": "Pre-Launch", "Day": 4, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_4", "Subject": "What deals should we send you?", "Purpose": "Preference Capture", "FCM ID": "NUR-03"},
    {"Phase": "Pre-Launch", "Day": 6, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_6", "Subject": "Local businesses are already in 👀", "Purpose": "Social Proof", "FCM ID": "NUR-04"},
    {"Phase": "Pre-Launch", "Day": 8, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_8", "Subject": "Invite friends. Get rewarded.", "Purpose": "Referral Ask", "FCM ID": "NUR-05"},
    {"Phase": "Pre-Launch", "Day": 11, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_11", "Subject": "We’re building GoNow for moments like this", "Purpose": "Behind the Scenes", "FCM ID": "NUR-06"},
    {"Phase": "Pre-Launch", "Day": 14, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_14", "Subject": "Launching soon in [City] ⏳", "Purpose": "Launch Countdown", "FCM ID": "NUR-07"},
    {"Phase": "Pre-Launch", "Day": 17, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_17", "Subject": "Sneak peek: deals you’ll see first", "Purpose": "Deal Preview", "FCM ID": "NUR-08"},
    {"Phase": "Pre-Launch", "Day": 19, "Channel": "Email", "Type": "Onboarding", "Trigger": "user_signup_day_19", "Subject": "Almost live 👀 Don’t miss the first drops", "Purpose": "Last Call", "FCM ID": "NUR-09"},
    {"Phase": "LAUNCH", "Day": 21, "Channel": "Email", "Type": "Marketing", "Trigger": "launch_day", "Subject": "It’s live! 🎉 GoNow deals just dropped", "Purpose": "Launch Announcement", "FCM ID": "LNCH-01"},
    {"Phase": "Launch", "Day": 23, "Channel": "Email", "Type": "Marketing", "Trigger": "launch_day_plus_2", "Subject": "New deals just added near you", "Purpose": "Reminder", "FCM ID": "LNCH-02"},
    {"Phase": "Launch", "Day": 25, "Channel": "Email", "Type": "Marketing", "Trigger": "launch_day_plus_4", "Subject": "Want texts when deals go live?", "Purpose": "SMS Opt-In", "FCM ID": "LNCH-03"},
    {"Phase": "Launch", "Day": 27, "Channel": "Email", "Type": "Marketing", "Trigger": "launch_day_plus_6", "Subject": "These deals are going fast 🔥", "Purpose": "Social Proof", "FCM ID": "LNCH-04"},
    {"Phase": "Launch", "Day": 30, "Channel": "Email", "Type": "Marketing", "Trigger": "launch_day_plus_9", "Subject": "Your next deal is waiting", "Purpose": "Habit Builder", "FCM ID": "LNCH-05"},
]

ongoing_triggers = [
    {"Trigger": "new_deal_posted", "Channel": "Push", "Audience": "Buyer", "Priority": "Normal", "Subject/Title": "New Deal Alert! 🚨", "Body/Description": "Check out this new deal in {{category}}...", "Config ID": "B-03"},
    {"Trigger": "cart_abandoned_5m", "Channel": "In-App", "Audience": "Buyer", "Priority": "-", "Subject/Title": "Order in progress", "Body/Description": "You have a deal waiting in your cart...", "Config ID": "IAM-03"},
    {"Trigger": "cart_abandoned_1h", "Channel": "Push", "Audience": "Buyer", "Priority": "High", "Subject/Title": "Still interested? 👀", "Body/Description": "It’s not too late to grab the deal...", "Config ID": "B-09"},
    {"Trigger": "order_reminder_24h", "Channel": "Push", "Audience": "Buyer", "Priority": "High", "Subject/Title": "Your deal is tomorrow! ⏰", "Body/Description": "You have an appointment at...", "Config ID": "B-09"},
    {"Trigger": "order_reminder_1h", "Channel": "Push", "Audience": "Buyer", "Priority": "High", "Subject/Title": "Your deal is in 1 hour! ⏳", "Body/Description": "Get ready! Your appointment...", "Config ID": "B-10"},
    {"Trigger": "new_order_received", "Channel": "Push", "Audience": "Seller", "Priority": "High", "Subject/Title": "New Order! 🎉", "Body/Description": "You just got a new booking...", "Config ID": "S-05"},
    {"Trigger": "order_cancelled", "Channel": "Push", "Audience": "Seller", "Priority": "High", "Subject/Title": "Order Cancelled ❌", "Body/Description": "Order #{{order_id}} has been cancelled.", "Config ID": "S-09"},
    {"Trigger": "order_receipt", "Channel": "Push", "Audience": "Buyer", "Priority": "High", "Subject/Title": "Order Confirmed", "Body/Description": "Your booking is confirmed.", "Config ID": "TX-01"},
    {"Trigger": "new_deals_in_area", "Channel": "Push", "Audience": "Buyer", "Priority": "Normal", "Subject/Title": "New Deals in {{city}} 📍", "Body/Description": "{{deal_count}} new deals just dropped...", "Config ID": "ACT-01"},
    {"Trigger": "app_open_count_1", "Channel": "In-App", "Audience": "Buyer", "Priority": "-", "Subject/Title": "Welcome to GoNow! 👋", "Body/Description": "First time here? Enable notifications...", "Config ID": "IAM-01"},
    {"Trigger": "view_category_beauty", "Channel": "In-App", "Audience": "Buyer", "Priority": "-", "Subject/Title": "Love Beauty Deals?", "Body/Description": "Tap here to see today's top 3...", "Config ID": "IAM-02"},
    {"Trigger": "booking_completed_3", "Channel": "In-App", "Audience": "Buyer", "Priority": "-", "Subject/Title": "Loving GoNow?", "Body/Description": "Mind leaving us a quick review?", "Config ID": "IAM-04"},
]

# Create DataFrames
df_seller_p1 = pd.DataFrame(seller_phase1_data)
df_seller_p2 = pd.DataFrame(seller_phase2_data)
df_seller_p3 = pd.DataFrame(seller_phase3_data)
df_buyer = pd.DataFrame(buyer_data)
df_ongoing = pd.DataFrame(ongoing_triggers)

output_path = r'c:\Users\Lenovo\agent\GoNow_Messaging_Timing_Sheet.xlsx'

try:
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        df_seller_p1.to_excel(writer, sheet_name='Seller Phase 1', index=False)
        df_seller_p2.to_excel(writer, sheet_name='Seller Phase 2', index=False)
        df_seller_p3.to_excel(writer, sheet_name='Seller Phase 3', index=False)
        df_buyer.to_excel(writer, sheet_name='Buyer Nurture & Launch', index=False)
        df_ongoing.to_excel(writer, sheet_name='Ongoing Triggers', index=False)
        
        # Formatting
        workbook = writer.book
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

        for sheet_name in ['Seller Phase 1', 'Seller Phase 2', 'Seller Phase 3', 'Buyer Nurture & Launch', 'Ongoing Triggers']:
            worksheet = writer.sheets[sheet_name]
            for column_cells in worksheet.columns:
                length = max(len(str(cell.value)) for cell in column_cells)
                worksheet.column_dimensions[column_cells[0].column_letter].width = min(length + 5, 50) # Cap width at 50
                
                cell = column_cells[0]
                cell.font = header_font
                cell.fill = header_fill
                cell.border = thin_border
            
            for row in worksheet.iter_rows():
                for cell in row:
                    cell.border = thin_border

    print(f"Excel file successfully created at: {output_path}")

except Exception as e:
    print(f"Error creating Excel file: {e}")
