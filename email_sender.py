import smtplib
import json
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class EmailSender:
    def __init__(self, config_path="email_config.json"):
        self.config = self._load_config(config_path)
        self.env = self.config.get("environment", "development")
        
        # Determine active provider credentials
        # For dev, we default to mailtrap sandbox
        # For prod, we can choose mailtrap_prod, sendgrid, or gmail
        if self.env == "development":
            self.provider = self.config["providers"]["mailtrap"]
        else:
            # Default to mailtrap_prod for now, can be changed to "sendgrid" etc.
            self.provider = self.config["providers"].get("mailtrap_prod") 
            
        print(f"📧 EmailSender initialized in [{self.env.upper()}] mode using host: {self.provider.get('host')}")

    def _load_config(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Config file not found: {path}")
        with open(path, "r") as f:
            return json.load(f)

    def send_email(self, to_email, subject, html_content, text_content=None):
        """
        Sends an email using the configured SMTP server.
        """
        sender_email = self.config.get("default_sender", "noreply@gonow.com")
        
        # Create message container
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = to_email

        # Create the body parts
        # If text_content is missing, strip HTML tags (basic fallback)
        if not text_content:
            text_content = "Please view this email in an HTML-compatible client."

        part1 = MIMEText(text_content, "plain")
        part2 = MIMEText(html_content, "html")

        # Attach parts into message container
        # According to RFC 2046, the last part of a multipart message, in this case
        # the HTML message, is best and preferred.
        msg.attach(part1)
        msg.attach(part2)

        try:
            # Connect to SMTP server
            host = self.provider["host"]
            port = self.provider["port"]
            user = self.provider["username"]
            pw = self.provider["password"]

            # Check if credentials are placeholders
            if "YOUR_" in user or "YOUR_" in pw:
                print(f"⚠️  SKIPPING SEND: Placeholder credentials detected for {host}.")
                print(f"   Subject: {subject}")
                print(f"   To: {to_email}")
                return False

            with smtplib.SMTP(host, port) as server:
                server.starttls()  # Secure the connection
                server.login(user, pw)
                server.sendmail(sender_email, to_email, msg.as_string())
            
            print(f"✅ Email sent successfully to {to_email}")
            return True

        except Exception as e:
            print(f"❌ Failed to send email: {e}")
            return False

# Usage Example:
if __name__ == "__main__":
    # Create a dummy config for testing if file doesn't exist
    if not os.path.exists("email_config.json"):
        print("Please create email_config.json first!")
    else:
        sender = EmailSender()
        sender.send_email(
            "test@example.com", 
            "Hello form GoNow!", 
            "<h1>Welcome!</h1><p>This is a test email.</p>", 
            "Welcome! This is a test email."
        )
