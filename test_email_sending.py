from email_sender import EmailSender

def test_connection():
    print("--- Testing Email Connection ---")
    
    sender = EmailSender()
    
    # Test Data
    recipient = "customer@example.com" # Required: Change this to your real email if testing Prod
    subject = "GoNow Test: Welcome Aboard 🚀"
    
    html_body = """
    <html>
      <body style="font-family: Arial, sans-serif;">
        <h1 style="color: #4472C4;">Welcome to GoNow!</h1>
        <p>This is a test email sent from your new <b>Python Email Agent</b>.</p>
        <p>If you are seeing this, the configuration is correct!</p>
        <hr>
        <p style="font-size: 12px; color: #888;">Sent via EmailSender module.</p>
      </body>
    </html>
    """
    
    text_body = "Welcome to GoNow! This is a test email. Use an HTML client to see the full version."

    # Send
    success = sender.send_email(recipient, subject, html_body, text_body)
    
    if success:
        print("\n🎉 Test Passed! Check your inbox (or Mailtrap sandbox).")
    else:
        print("\n⚠️ Test Failed. Check your credentials in email_config.json.")

if __name__ == "__main__":
    test_connection()
