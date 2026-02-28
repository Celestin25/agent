import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# Define the data based on the user's screenshots and adding "Best Content"
data = [
    {
        "User": "Buyer",
        "Message": "Thank you for joining the waitlist",
        "Message Type": "Acct Admin",
        "Format": "Email",
        "Content Title/ Subject Line": "Welcome to GoNow! Here is what comes next",
        "Content Text": "Hi [Name],\n\nWelcome aboard! My name is [Founder Name], CEO of GoNow. We built GoNow to help you find the best last-minute local deals.\n\nYou are now on the exclusive waitlist. We will notify you the moment we launch in your city.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "We launched, please complete your profile and set up your account",
        "Message Type": "Acct Admin",
        "Format": "Email",
        "Content Title/ Subject Line": "Action Needed: Complete Your GoNow Profile",
        "Content Text": "Dear GoNow Member,\n\nWe are excited to announce that GoNow is officially live! To start booking deals, you need to complete your profile setup.\n\n[Button: Complete Profile]\n\nThis will only take a moment and ensures you get matched with the best offers nearby.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Check out our first deal!!",
        "Message Type": "General Marketing",
        "Format": "In App, Push",
        "Content Title/ Subject Line": "Start using GoNow today: First Deal Dropped! 🚀",
        "Content Text": "It's time to start saving. Our inaugural deal is live and waiting for you. Tap to view details and book your first experience.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "We think you would like this deal",
        "Message Type": "General Marketing",
        "Format": "In App, Push",
        "Content Title/ Subject Line": "Recommended for you: 50% Off Spa Days",
        "Content Text": "Based on your preferences, we found a deal that fits you perfectly. Enjoy a premium spa experience at half the price.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "This deal is hot, book before it's gone!",
        "Message Type": "General Marketing",
        "Format": "In App, Push",
        "Content Title/ Subject Line": "High Demand: 5-Star Steakhouse Dinner",
        "Content Text": "This offer is receiving high engagement. Tables are limited. Secure your reservation now to avoid missing out.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "It's not too late to buy the deal in your cart",
        "Message Type": "Personalized Marketing",
        "Format": "In App, Push",
        "Content Title/ Subject Line": "Action Required: Items in your cart",
        "Content Text": "You have items pending in your cart. High-demand deals expire quickly. Click here to complete your purchase.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "This deal is going fast. 2 spots left!",
        "Message Type": "General Marketing",
        "Format": "In App, Push",
        "Content Title/ Subject Line": "Urgent: Only 2 Spots Remaining",
        "Content Text": "Inventory Alert: The [Activity Name] is almost fully booked. Reserve one of the final 2 spots immediately.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Summary of deals you might like",
        "Message Type": "Personalized Marketing",
        "Format": "Email",
        "Content Title/ Subject Line": "Your Weekly Selection: Top Picks for [Date]",
        "Content Text": "Here are the top deals curated specifically for you this week:\n\n1. [Deal 1]\n2. [Deal 2]\n3. [Deal 3]\n\nLogin to GoNow to view full details.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Personalized marketing promo",
        "Message Type": "Personalized Marketing",
        "Format": "Email, Push, In App",
        "Content Title/ Subject Line": "Exclusive Offer: $10 Credit Added to Your Account",
        "Content Text": "We have added a $10 credit to your GoNow account. This credit is valid for use on any booking made within the next 48 hours.\n\n[Button: Redeem Now]",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Thank you for your purchase here are your order details",
        "Message Type": "Order Details",
        "Format": "Email",
        "Content Title/ Subject Line": "Order Confirmation: #528991",
        "Content Text": "Thank you for your purchase. Your booking at [Business Name] has been confirmed.\n\nOrder Details:\nDate: [Date]\nTime: [Time]\nReference: #528991\n\nView full receipt in the app.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Your deal is 1 day away!",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Reminder: Your Appointment is Tomorrow",
        "Content Text": "This is a reminder that you have an upcoming booking at [Business Name] tomorrow at [Time]. Please review the location details in the app.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Your deal is 1 hour away",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Upcoming: Appointment in 1 Hour",
        "Content Text": "Your booking begins in 1 hour. Please ensure you arrive 5 minutes early.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Your deal is 30 min away",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Navigation: Directions to [Business Name]",
        "Content Text": "It is time to head to your appointment. Tap here for the quickest route to [Business Name].",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Your deal is around the corner. Enjoy!",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Service Starting Soon",
        "Content Text": "You have arrived! We hope you enjoy your experience at [Business Name].",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "You received a message from your Seller",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "New Message from [Business Name]",
        "Content Text": "You have received a secure message from the seller regarding your order. Please log in to the Client Portal to view and reply.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "The back and forth email alerts",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "New Reply: Regarding Order #528991",
        "Content Text": "There is a new update in your support conversation. Click here to read the latest response.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Did you enjoy your order? How did it go? Leave a rating, tip",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Feedback Request: How was your experience?",
        "Content Text": "Thank you for choosing GoNow. We would value your feedback on your recent visit to [Business Name].\n\n[Button: Rate Experience]",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Reminder to leave a rating, tip, review",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Reminder: Please Rate Your Visit",
        "Content Text": "We noticed you haven't rated your experience yet. Your review helps maintain our quality standards.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Update your credit card or profile info",
        "Message Type": "Acct Admin",
        "Format": "Email",
        "Content Title/ Subject Line": "Action Needed: Update Payment Information",
        "Content Text": "Dear Client,\n\nWe were unable to process your payment method. Please update your billing information immediately to prevent service interruption.\n\n[Button: Update Payment]",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "Please complete your customer satisfaction survey",
        "Message Type": "Acct Admin",
        "Format": "Email",
        "Content Title/ Subject Line": "We Value Your Opinion",
        "Content Text": "Help us improve GoNow. Please take a moment to complete this brief satisfaction survey regarding your recent use of our platform.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "You've successfully canceled Order #XXX",
        "Message Type": "Order Details",
        "Format": "Email",
        "Content Title/ Subject Line": "Cancellation Processed: Order #XXX",
        "Content Text": "This email confirms that Order #XXX has been successfully canceled. No further action is required on your part.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "GoNow Order Cancellation - Order#XXX was canceled by seller",
        "Message Type": "Order Details",
        "Format": "In App, Push, Email",
        "Content Title/ Subject Line": "Important Update: Order #XXX Canceled",
        "Content Text": "We regret to inform you that your order #XXX has been canceled by the seller. A full refund has been initiated.",
        "Content Status": "Finalized"
    },
    {
        "User": "Buyer",
        "Message": "GoNow Refund - Order#XXX has been processed",
        "Message Type": "Order Details",
        "Format": "Email",
        "Content Title/ Subject Line": "Refund Confirmation: Order #XXX",
        "Content Text": "Your refund for Order #XXX has been processed. The funds should appear in your account within 3-5 business days depending on your bank.",
        "Content Status": "Finalized"
    }
]

# Create DataFrame
df = pd.DataFrame(data)

# Output path
output_path = r'c:\Users\Lenovo\agent\App_Content_Filled_v2.xlsx'

try:
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='App Content', index=False)
        
        # Access workbook and sheet for formatting
        workbook = writer.book
        worksheet = writer.sheets['App Content']
        
        # Define styles
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="800000", end_color="800000", fill_type="solid") # Dark Red matches screenshot roughly
        
        # Define specific column colors based on screenshot hints (approximate)
        # Message Type: Acct Admin (Pinkish), Marketing (Blueish), Order Details (Greenish)
        # This is a bit complex for a simple script without conditional formatting rules, 
        # so I will stick to a clean professional look: Bold Headers, Auto-width.
        
        thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
        
        # Format Headers
        for cell in worksheet[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = thin_border
            
        # Format Cells and Auto-width
        for column_cells in worksheet.columns:
            length = max(len(str(cell.value)) for cell in column_cells)
            # Add a little extra space
            worksheet.column_dimensions[column_cells[0].column_letter].width = min(length + 5, 60)
            
            for cell in column_cells:
                 cell.border = thin_border
                 # Wrap text for long content
                 if column_cells[0].value in ["Message", "Content Title/ Subject Line", "Content Text"]:
                     cell.alignment = Alignment(wrap_text=True, vertical='top')
                 else:
                     cell.alignment = Alignment(vertical='top')

    print(f"Excel file successfully created at: {output_path}")

except Exception as e:
    print(f"Error creating Excel file: {e}")
