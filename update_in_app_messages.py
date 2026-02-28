import json
import os

# Path to the JSON file
json_path = r'c:\Users\Lenovo\agent\in_app_messages.json'

# The "Best Content" mapping (New Title, New Body) for existing IDs
# Mapped based on intent analysis between existing JSON and new Excel content
updates = {
    "IAM-01": { # Welcome / First Open
        "title": "Start using GoNow today: First Deal Dropped! 🚀",
        "body": "It's time to start saving. Our inaugural deal is live and waiting for you. Tap to view details and book your first experience."
    },
    "IAM-02": { # Beauty / Category View
        "title": "Recommended for you: 50% Off Spa Days",
        "body": "Based on your preferences, we found a deal that fits you perfectly. Enjoy a premium spa experience at half the price."
    },
    "IAM-03": { # Cart Abandoned
        "title": "Action Required: Items in your cart",
        "body": "You have items pending in your cart. High-demand deals expire quickly. Click here to complete your purchase."
    },
    "IAM-04": { # Review / Booking Completed
        "title": "Feedback Request: How was your experience?",
        "body": "Thank you for choosing GoNow. We would value your feedback on your recent visit. Your review helps maintain our quality standards."
    },
    "IAM-B05": { # Enable SMS (Launch Day + 4) -> Mapping to "This deal is hot" or similar urgency? 
                 # Or maybe "Start using GoNow today" style? 
                 # Let's keep specific functionality but upgrade tone.
        "title": "Don't Miss Out: Enable SMS Alerts 📱",
        "body": "The best deals sell out in minutes. Enable SMS notifications to get instant alerts for exclusive drops near you."
    },
    "IAM-S01": { # Seller Profile
        "title": "Action Needed: Complete Your Profile",
        "body": "You are 80% there! meaningful interactions start with a complete profile. Add your business hours to finalize your setup."
    },
    "IAM-S02": { # Seller First Deal
        "title": "Maximize Revenue: Post Your First Deal",
        "body": "Sellers who post in their first week see 3x higher engagement. Create your first listing today to start attracting customers."
    },
    "IAM-B06": { # Preferences
        "title": "Customize Your Feed ❤️",
        "body": "Help us Curate the best deals for you. Tell us your preferences so we can show you more of what you love."
    }
}

try:
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    updated_count = 0
    for message in data.get('in_app_messages', []):
        msg_id = message.get('id')
        if msg_id in updates:
            print(f"Updating {msg_id}...")
            message['title'] = updates[msg_id]['title']
            message['body'] = updates[msg_id]['body']
            updated_count += 1

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully updated {updated_count} messages in {json_path}")

except Exception as e:
    print(f"Error updating JSON file: {e}")
