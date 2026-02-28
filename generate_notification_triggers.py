import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Define the "Gold Standard" Content Map (LOGIC & CONTENT ONLY)
# The ORDER and TITLES will be defined in 'ordered_notifications' below.
content_map = {
    # --- BUYER ---
    "Thank you for joining the email list": {
        "Trigger": "Immediately after user submits the 'Join Waitlist' form (pre-launch).",
        "Subject": "You’re on the list 🎉",
        "Body": "Hi [Name],\n\nWelcome to GoNow! You are officially on the exclusive waitlist. We will notify you the moment we launch in your city.",
        "YesNo": "Yes"
    },
    "We launched, please complete your profile and set up your account.": {
        "Trigger": "Day 0: Sent immediately after account creation triggers 'Active' status but 'Profile_Complete' is False.",
        "Subject": "Action Needed: Complete Your GoNow Profile",
        "Body": "Welcome to GoNow! To start booking exclusive local deals, you need to complete your profile.\n\n[Link: Complete Profile]",
        "YesNo": "Yes"
    },
    "Check out our first deal!!": {
        "Trigger": "Global Broadcast: First deal goes live in the user's primary city.",
        "Subject": "First Deal Dropped! 🚀",
        "Body": "It's time. Our inaugural deal is live. Tap to view details and book your first experience before it's gone.",
        "YesNo": "Yes"
    },
    "We think you would like this deal": {
        "Trigger": "Algo: New deal matches user's 'Preferred Categories' AND is within 5 miles.",
        "Subject": "Recommended for you: [Deal Name]",
        "Body": "Based on your interest in [Category], we found a deal you'll love. [Deal Name] is available now.",
        "YesNo": "No"
    },
    "This deal is hot, book before it's gone!": {
        "Trigger": "Velocity: Deal receives >50 views in 1 hour OR >5 bookings in 30 mins.",
        "Subject": "Trending: [Deal Name] is selling fast 🔥",
        "Body": "This offer is receiving high engagement. Secure your spot now to avoid missing out.",
        "YesNo": "Yes"
    },
    "It’s not too late to buy the deal in your cart": {
        "Trigger": "Abandonment: User adds to cart but does not checkout within 15 minutes.",
        "Subject": "Still interested? [Deal Name] is waiting",
        "Body": "You left something great in your cart. High-demand deals expire quickly. Tap to complete your booking.",
        "YesNo": "Yes"
    },
    "This deal is going fast. 2 spots left!": {
        "Trigger": "Inventory: Available quantity drops to <= 2.",
        "Subject": "Urgent: Only 2 Spots Remaining",
        "Body": "Inventory Alert: [Deal Name] is almost fully booked. Reserve one of the final spots immediately.",
        "YesNo": "Yes"
    },
    "Summary of deals you might like": {
        "Trigger": "Weekly Digest: Sent every Friday at 10 AM local time.",
        "Subject": "Weekend Picks: Top Deals for You",
        "Body": "Here are the top rated deals in [City] this week:\n\n1. [Deal 1]\n2. [Deal 2]\n3. [Deal 3]",
        "YesNo": "No"
    },
    "Thank you for your purchase here are your order details": {
        "Trigger": "Transactional: sent immediately upon successful payment.",
        "Subject": "Order Confirmation: #[Order ID]",
        "Body": "Thank you for your purchase. Your booking at [Business Name] is confirmed.\n\nDate: [Date]\nTime: [Time]\nRef: #[Order ID]",
        "YesNo": "Yes"
    },
    "Your deal is 1 day away!": {
        "Trigger": "Time-based: 24 hours before 'Start Time' of the booking.",
        "Subject": "Reminder: Your Booking is Tomorrow",
        "Body": "You have a booking at [Business Name] tomorrow at [Time].\n\nNeed to reschedule? Please contact the seller immediately.",
        "YesNo": "Yes"
    },
    "Your deal is 1 hour away": {
        "Trigger": "Time-based: 60 minutes before 'Start Time'.",
        "Subject": "Upcoming: Appointment in 1 Hour",
        "Body": "Your booking begins soon. Please ensure you are ready to head to [Business Name].",
        "YesNo": "Yes"
    },
    "Your deal is 30 min away": {
        "Trigger": "Time-based: 30 minutes before 'Start Time'.",
        "Subject": "Head to [Business Name]",
        "Body": "It's time to go! Tap for directions to your appointment.",
        "YesNo": "No"
    },
    "Your deal is around the corner. Enjoy!": {
        "Trigger": "Geo-fence: User device enters 100m radius of Business Location near start time.",
        "Subject": "You've Arrived!",
        "Body": "Welcome to [Business Name]. Please show your Order #[Order ID] to check in.",
        "YesNo": "No"
    },
    "You received a message from your Seller": {
        "Trigger": "Chat: Seller sends a message via the Order Chat portal.",
        "Subject": "New Message from [Business Name]",
        "Body": "[Business Name] sent you a message regarding Order #[Order ID]. Tap to reply.",
        "YesNo": "Yes"
    },
    "Did you enjoy your order? How did it go?  Leave a rating, tip, review": {
        "Trigger": "Post-Event: 1 hour after 'End Time' of the booking.",
        "Subject": "How was your experience?",
        "Body": "Thanks for visiting [Business Name]. Please take a moment to rate your experience and leave a tip if you enjoyed it.",
        "YesNo": "Yes"
    },
    "Reminder to rate the Seller": {
        "Trigger": "Post-Event: 24 hours after 'End Time' if no review submitted.",
        "Subject": "Don't forget to rate your experience",
        "Body": "We'd love to hear what you thought of [Business Name].",
        "YesNo": "Yes"
    },
    "Update your credit card or profile info": {
        "Trigger": "Triggered when a payment method fails or expires.",
        "Subject": "Action Required: Update Payment Information",
        "Body": "We were unable to process your recent payment. Please update your billing information.",
        "YesNo": "Yes"
    },
    "Please complete the GoNow customer satisfaction survey": {
        "Trigger": "Lifecycle: Sent 30 days after first booking.",
        "Subject": "How are we doing?",
        "Body": "We'd love your feedback on GoNow. Take our 2-minute survey.",
        "YesNo": "Yes"
    },
    "You've successfully canceled Order #XXX": {
        "Trigger": "Action: User successfully cancels an order within the allowed window.",
        "Subject": "Cancellation Confirmed: Order #[Order ID]",
        "Body": "Your order has been canceled. A refund of [Amount] has been initiated and will appear in 3-5 days.",
        "YesNo": "Yes"
    },
    "GoNow Order Cancellation - Order#XXX was canceled by the Seller": {
        "Trigger": "Exception: Seller cancels the order.",
        "Subject": "Important: Order #[Order ID] Canceled",
        "Body": "We're sorry. [Business Name] had to cancel your order. A full refund + $5 credit has been applied to your account.",
        "YesNo": "Yes"
    },
    "GoNow Refund - Order#XXX has been processed": {
        "Trigger": "Financial: Refund processing confirmed by Stripe.",
        "Subject": "Refund Processed: Order #[Order ID]",
        "Body": "A refund of [Amount] has been sent to your card ending in [Last4].",
        "YesNo": "Yes"
    },

    # --- SELLER ---
    "Thank you for creating an account": {
        "Trigger": "Immediate: After Seller Sign-up form submission.",
        "Subject": "Welcome to GoNow Partner Program",
        "Body": "Hi [Name],\n\nWelcome! You've taken the first step. Please verify your email to access the Seller Portal.",
        "YesNo": "Yes"
    },
    "Complete your Seller onboarding so you can start creating deals": {
         "Trigger": "Day 1: If account is created but Business Profile is incomplete.",
        "Subject": "Finish Setup: Listings are waiting",
        "Body": "Complete your profile now to start posting deals.",
        "YesNo": "Yes"
    },
    "You're one step away from being able to start selling!  Finish your set up.": {
        "Trigger": "Day 3: If Profile is complete but Payout/Stripe is not connected.",
        "Subject": "Action Needed: Connect Payout Method",
        "Body": "To receive payments for your deals, you must connect a bank account via Stripe.",
        "YesNo": "Yes"
    },
    "Congratulations! Your GoNow Seller Account is now active!": {
        "Trigger": "Status Change: Admin approves the Seller account.",
        "Subject": "You are Live! Start Posting Deals",
        "Body": "Your account has been verified. Create your first deal today!",
        "YesNo": "Yes"
    },
    "Congratulations! Your deal is live & visible to customers": {
        "Trigger": "Action: Seller hits 'Publish' on a deal.",
        "Subject": "Deal Published: [Deal Name]",
        "Body": "Your deal is now live and visible to customers in [City]. Good luck!",
        "YesNo": "Yes"
    },
    "Congratulations! You received a GoNow order # - burger & fries combo": {
        "Trigger": "Transactional: New booking received.",
        "Subject": "New Order! #[Order ID]",
        "Body": "Cha-ching! [Customer Name] just booked [Deal Name]. \nTime: [Time]\n\nTap to view order details.",
        "YesNo": "Yes"
    },
    "Reminder: Order#XXX - facial & massage starts in 1 hour": {
        "Trigger": "Time-based: 1 hour before scheduled service.",
        "Subject": "Upcoming Order: [Customer Name]",
        "Body": "Prep reminder: You have a booking with [Customer Name] in 60 minutes.",
        "YesNo": "Yes"
    },
    "Reminder: Event#XXX - burger & fries combo starts in 1 hour": {
         "Trigger": "Time-based: 1 hour before scheduled event.",
        "Subject": "Upcoming Event: [Event Name]",
        "Body": "Prep reminder: Your event [Event Name] starts in 60 minutes.",
        "YesNo": "Yes"
    },
    "Did you deliver Order #XX? How did it go? Remember to close the Order": {
        "Trigger": "Time-based: 30 mins after 'End Time'.",
        "Subject": "Action: Confirm Delivery",
        "Body": "Did you deliver order #[Order ID]? Confirm now to release payment.",
        "YesNo": "Yes"
    },
    "Need help closing Order #XX; the sooner your close the sooner you get paid": {
        "Trigger": "Time-based: 24 hours after 'End Time'.",
        "Subject": "Action Required: Open Order #[Order ID]",
        "Body": "We noticed this order is still open. Do you need assistance?",
        "YesNo": "Yes"
    },
    "Thank you for closing Order#XXX; we will process your payment": {
        "Trigger": "Action: Seller marks order as 'Completed'.",
        "Subject": "Order Closed: #[Order ID]",
        "Body": "Payment for this order will be included in your next payout.",
        "YesNo": "Yes"
    },
    "GoNow Order Cancellation - Order#XXX was canceled by the buyer": {
        "Trigger": "Exception: Buyer cancels the order.",
        "Subject": "Canceled: Order #[Order ID]",
        "Body": "The buyer has canceled this order. The slot has been released back to inventory.",
        "YesNo": "Yes"
    },
    "Your earnings for X time period are on the way": {
        "Trigger": "Financial: Weekly Payout cycle processing.",
        "Subject": "Payout Sent: [Amount]",
        "Body": "Your earnings for [Date Range] have been transferred to your bank account.",
        "YesNo": "Yes"
    },
    "Please complete our Seller satisfaction survey of your GoNow experience": {
        "Trigger": "Lifecycle: Sent 30 days after first payout.",
        "Subject": "How is selling on GoNow?",
        "Body": "We'd love your feedback to improve the seller experience.",
        "YesNo": "Yes"
    },
    "You have successfully cancelled Order#XXX": {
        "Trigger": "Action: Seller cancels an order.",
        "Subject": "Cancellation: Order #[Order ID]",
        "Body": "You canceled Order #[Order ID]. The customer has been refunded.",
        "YesNo": "Yes"
    },
    "Your account has been flagged for excessive cancellations": {
        "Trigger": "Risk: Cancellation rate > 15%.",
        "Subject": "Warning: High Cancellation Rate",
        "Body": "Your recent cancellation rate is higher than our standard.",
        "YesNo": "Yes"
    },
    "You received a message for Order #XXX": {
        "Trigger": "Chat: Buyer sends a message.",
        "Subject": "New Customer Message",
        "Body": "You have a new message from [Customer Name]. Tap to reply.",
        "YesNo": "Yes"
    },
    "You have a negative balance, your credit card has been charged": {
        "Trigger": "Financial: Account balance < 0.",
        "Subject": "Payment Due: Negative Balance",
        "Body": "Your account has a negative balance of [Amount]. We will charge your card on file.",
        "YesNo": "No"
    },
    "GoNow System outages or software updates": {
        "Trigger": "System: Maintenance window scheduled.",
        "Subject": "Maintenance Notice",
        "Body": "GoNow will undergo scheduled maintenance.",
        "YesNo": "Yes"
    },
    "Updates to policy or privacy statements": {
        "Trigger": "Legal: Terms of Service update.",
        "Subject": "Policy Update",
        "Body": "We have updated our Terms of Service and Privacy Policy. Please review the changes here.",
        "YesNo": "Yes"
    },
    "You have a message from GoNow Support": {
        "Trigger": "Support: Admin sends manual message.",
        "Subject": "Message from GoNow Support",
        "Body": "You have a new message from our support team.",
        "YesNo": "Yes"
    }
}

# HARDCODED ORDER to Match Screenshots (Rows 1-42)
ordered_notifications = [
    # 1. Buyer
    {"User": "Buyer", "Title": "Thank you for joining the email list", "MsgType": "Acct Admin", "Format": "Email"},
    # 2
    {"User": "Buyer", "Title": "We launched, please complete your profile and set up your account.", "MsgType": "Acct Admin", "Format": "Email"},
    # 3
    {"User": "Buyer", "Title": "Check out our first deal!!", "MsgType": "General Marketing", "Format": "In App, Push"},
    # 4
    {"User": "Buyer", "Title": "We think you would like this deal", "MsgType": "General Marketing", "Format": "In App, Push"},
    # 5
    {"User": "Buyer", "Title": "This deal is hot, book before it's gone!", "MsgType": "General Marketing", "Format": "In App, Push"},
    # 6
    {"User": "Buyer", "Title": "It’s not too late to buy the deal in your cart", "MsgType": "Personalized Marketing", "Format": "In App, Push"},
    # 7
    {"User": "Buyer", "Title": "This deal is going fast. 2 spots left!", "MsgType": "General Marketing", "Format": "In App, Push"},
    # 8
    {"User": "Buyer", "Title": "Summary of deals you might like", "MsgType": "Personalized Marketing", "Format": "Email"},
    # 9
    {"User": "Buyer", "Title": "Thank you for your purchase here are your order details", "MsgType": "Order Details", "Format": "Admin Email"},
    # 10
    {"User": "Buyer", "Title": "Your deal is 1 day away!", "MsgType": "Order Details", "Format": "Admin Email"},
    # 11
    {"User": "Buyer", "Title": "Your deal is 1 hour away", "MsgType": "Order Details", "Format": "In App, Push"},
    # 12
    {"User": "Buyer", "Title": "Your deal is 30 min away", "MsgType": "Order Details", "Format": ""}, # Format empty in logic sheet sometimes
    # 13
    {"User": "Buyer", "Title": "Your deal is around the corner. Enjoy!", "MsgType": "Order Details", "Format": ""},
    # 14
    {"User": "Buyer", "Title": "You received a message from your Seller", "MsgType": "Order Details", "Format": "In App, Push, Admin Email"},
    # 15
    {"User": "Buyer", "Title": "Did you enjoy your order? How did it go?  Leave a rating, tip, review", "MsgType": "Order Details", "Format": "In App, Push, Admin Email"},
    # 16
    {"User": "Buyer", "Title": "Reminder to rate the Seller", "MsgType": "Order Details", "Format": "Admin Email"},
    # 17
    {"User": "Buyer", "Title": "Update your credit card or profile info", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 18
    {"User": "Buyer", "Title": "Please complete the GoNow customer satisfaction survey", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 19
    {"User": "Buyer", "Title": "You've successfully canceled Order #XXX", "MsgType": "Order Details", "Format": "Admin Email"},
    # 20
    {"User": "Buyer", "Title": "GoNow Order Cancellation - Order#XXX was canceled by the Seller", "MsgType": "Order Details", "Format": "In App, Push, Admin Email"},
    # 21
    {"User": "Buyer", "Title": "GoNow Refund - Order#XXX has been processed", "MsgType": "Order Details", "Format": "Admin Email"},
    
    # --- Seller ---
    # 22
    {"User": "Seller", "Title": "Thank you for creating an account", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 23
    {"User": "Seller", "Title": "Complete your Seller onboarding so you can start creating deals", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 24
    {"User": "Seller", "Title": "You're one step away from being able to start selling!  Finish your set up.", "MsgType": "Acct Admin", "Format": "In App, Push, Admin Email"},
    # 25
    {"User": "Seller", "Title": "Congratulations! Your GoNow Seller Account is now active!", "MsgType": "Acct Admin", "Format": "Admin Email, Push"},
    # 26
    {"User": "Seller", "Title": "Congratulations! Your deal is live & visible to customers", "MsgType": "Deal Details", "Format": "Push, Admin Email"},
    # 27
    {"User": "Seller", "Title": "Congratulations! You received a GoNow order # - burger & fries combo", "MsgType": "Order Details", "Format": "Push, Admin Email"},
    # 28
    {"User": "Seller", "Title": "Reminder: Order#XXX - facial & massage starts in 1 hour", "MsgType": "Order Details", "Format": "Push, Admin Email"},
    # 29
    {"User": "Seller", "Title": "Reminder: Event#XXX - burger & fries combo starts in 1 hour", "MsgType": "Order Details", "Format": "Push, Admin Email"},
    # 30
    {"User": "Seller", "Title": "Did you deliver Order #XX? How did it go? Remember to close the Order", "MsgType": "Order Details", "Format": "In App, Push, Admin Email"},
    # 31
    {"User": "Seller", "Title": "Need help closing Order #XX; the sooner your close the sooner you get paid", "MsgType": "Order Details", "Format": "Push, Admin Email"},
    # 32
    {"User": "Seller", "Title": "Thank you for closing Order#XXX; we will process your payment", "MsgType": "Order Details", "Format": "Admin Email"},
    # 33
    {"User": "Seller", "Title": "GoNow Order Cancellation - Order#XXX was canceled by the buyer", "MsgType": "Order Details", "Format": "Push, Admin Email"},
    # 34
    {"User": "Seller", "Title": "Your earnings for X time period are on the way", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 35
    {"User": "Seller", "Title": "Please complete our Seller satisfaction survey of your GoNow experience", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 36
    {"User": "Seller", "Title": "You have successfully cancelled Order#XXX", "MsgType": "Order Details", "Format": "Admin Email"},
    # 37
    {"User": "Seller", "Title": "Your account has been flagged for excessive cancellations", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 38
    {"User": "Seller", "Title": "You received a message for Order #XXX", "MsgType": "Order Details", "Format": "Push, Admin Email"},
    # 39
    {"User": "Seller", "Title": "You have a negative balance, your credit card has been charged", "MsgType": "", "Format": ""},
    # 40
    {"User": "Both", "Title": "GoNow System outages or software updates", "MsgType": "Acct Admin", "Format": "Admin Email"},
    # 41
    {"User": "Both", "Title": "Updates to policy or privacy statements", "MsgType": "Acct Admin", "Format": "In App"},
    # 42
    {"User": "Both", "Title": "You have a message from GoNow Support", "MsgType": "Acct Admin", "Format": "Admin Email"}
]

output_file = r"c:\Users\Lenovo\agent\GoNow_Notification_Triggers_Final_v2.xlsx"

try:
    print(f"Creating exact screenshot match at: {output_file}")
    
    new_rows = []
    
    for item in ordered_notifications:
        notification_name = item["Title"]
        
        # Default Logic from Map or Blank
        trigger_val = ""
        subject_val = ""
        body_val = ""
        yes_no_val = "Yes" # Default
        
        if notification_name in content_map:
            data = content_map[notification_name]
            trigger_val = data["Trigger"]
            subject_val = data["Subject"]
            body_val = data["Body"]
            yes_no_val = data["YesNo"]
        else:
            print(f"Warning: No logic map found for: {notification_name}")
            
        new_row = {
            "User": item['User'],
            "Tr Notification": notification_name,
            "Yes or No": yes_no_val,
            "Message Type": item['MsgType'],
            "Format": item['Format'],
            "TRIGGER / RULE - when this happens": trigger_val,
            "Content Subject": subject_val,
            "Content": body_val
        }
        new_rows.append(new_row)
        
    df_output = pd.DataFrame(new_rows)
    
    # Writer and Styling
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df_output.to_excel(writer, sheet_name='Notifications', index=False)
        workbook = writer.book
        worksheet = writer.sheets['Notifications']
        
        # --- Same Styling as Before ---
        header_font = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
        header_fill = PatternFill(start_color="800000", end_color="800000", fill_type="solid") # Dark Red
        
        center_align = Alignment(horizontal='center', vertical='top', wrap_text=True)
        left_align = Alignment(horizontal='left', vertical='top', wrap_text=True)
        
        border = Border(
            left=Side(style='thin', color='D9D9D9'),
            right=Side(style='thin', color='D9D9D9'),
            top=Side(style='thin', color='D9D9D9'),
            bottom=Side(style='thin', color='D9D9D9')
        )

        # Apply Header Styles
        for cell in worksheet[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = center_align

        # Column Widths
        widths = {
            'A': 10,  # User
            'B': 50,  # Tr Notification
            'C': 10,  # Yes/No
            'D': 15,  # Message Type
            'E': 15,  # Format
            'F': 50,  # Trigger
            'G': 40,  # Subject
            'H': 60   # Content
        }
        for col, w in widths.items():
            worksheet.column_dimensions[col].width = w
            
        # Row Styles
        for row in worksheet.iter_rows(min_row=2):
            for cell in row:
                cell.border = border
                cell.alignment = left_align
                
                # Center specific columns
                if cell.column_letter in ['A', 'C']:
                    cell.alignment = center_align
                
                # User Colors
                if cell.column == 1:
                    val = str(cell.value)
                    if val == "Buyer":
                         cell.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
                    elif val == "Seller":
                         cell.fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
                    elif val == "Both":
                         cell.fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
                
                # Message Type Colors
                if cell.column == 4:
                     val = str(cell.value)
                     if "Marketing" in val:
                         cell.fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
                     elif "Order" in val:
                         cell.fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
                     elif "Acct" in val:
                         cell.fill = PatternFill(start_color="FAD9D5", end_color="FAD9D5", fill_type="solid")
                         
        print(f"File created successfully: {output_file}")
            
except Exception as e:
    print(f"Error: {e}")
