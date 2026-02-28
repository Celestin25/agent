import os
from email_renderer import EmailRenderer

def generate_previews():
    renderer = EmailRenderer()
    output_dir = "email_previews"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    # List of templates to preview and their specific mock data
    templates = [
        # Customer Nurture
        ("customer_welcome.html", {"first_name": "Sarah", "city": "Bethesda"}),
        ("customer_education.html", {"first_name": "Mike"}), 
        ("customer_preferences.html", {"first_name": "Jenny"}),
        ("customer_social_proof.html", {"first_name": "David", "city": "Bethesda"}),
        ("customer_referral.html", {"first_name": "Alex", "referral_link": "https://gonow.com/ref/123"}),
        ("customer_founder_story.html", {"first_name": "Sam"}),
        ("customer_launch_countdown.html", {"first_name": "Chris", "city": "Bethesda"}),
        ("customer_deal_preview.html", {"first_name": "Pat"}),
        ("customer_last_call.html", {"first_name": "Taylor"}),
        ("customer_launch_live.html", {"first_name": "Jordan", "city": "Bethesda"}),
        ("customer_new_deals.html", {"first_name": "Casey", "zip_code": "20814"}),
        ("customer_sms_optin.html", {"first_name": "Riley"}),
        ("customer_social_proof_hard.html", {"first_name": "Jamie"}),
        ("customer_habit_builder.html", {"first_name": "Morgan"}),
        
        # Seller Acquisition
        ("seller_intro.html", {"business_name": "Joe's Pizza", "city": "Bethesda"}),
        ("seller_problem_opp.html", {"business_name": "Spa Luxe"}),
        ("seller_how_it_works.html", {"business_name": "Yoga Studio"}),
        ("seller_vision.html", {"business_name": "Bistro 55"}),

        # Transactional
        ("receipt.html", {
            "order_id": "GN-10293",
            "first_name": "Jessica",
            "business_name": "Lumina Spa",
            "appointment_date": "Oct 24, 2026",
            "appointment_time": "2:00 PM",
            "service_name": "60m Swedish Massage",
            "total_amount": "45.00",
            "order_link": "#", 
            "support_link": "#"
        }),
        ("deal_alert.html", {
            "first_name": "Tom",
            "category": "Dining",
            "deal_title": "50% Off Sushi Platter",
            "business_name": "Sushi Ko",
            "deal_link": "#"
        }),
        ("order_reminder.html", {
            "first_name": "Jessica",
            "business_name": "Lumina Spa",
            "time_remaining": "1 hour",
            "appointment_time": "2:00 PM",
             "order_link": "#"
        }),
        ("order_cancelled.html", {
             "first_name": "Jessica",
             "order_id": "GN-10293",
             "business_name": "Lumina Spa",
             "refund_amount": "45.00"
        })
    ]

    print(f"Generating previews in '{output_dir}'...")
    
    for template_name, context in templates:
        # check if file exists
        if not os.path.exists(os.path.join("email_templates", template_name)):
            print(f"Skipping {template_name} (File not found)")
            continue

        try:
            html_content = renderer.render(template_name, context)
            output_path = os.path.join(output_dir, template_name)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(html_content)
            print(f"Generated: {output_path}")
        except Exception as e:
            print(f"Error generating {template_name}: {e}")

if __name__ == "__main__":
    generate_previews()
