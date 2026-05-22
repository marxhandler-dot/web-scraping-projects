# Load environment variables from the .env file
from dotenv import load_dotenv

import os

# smtplib allows Python to send emails using an SMTP server
import smtplib

load_dotenv()


# Retrieve sensitive information stored in the .env file
app_password = os.getenv("gmail_pass")
sender_email = os.getenv("gmail_add")
receiver_email = os.getenv("recipient_email")


# Gmail SMTP server configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465


# Function responsible for sending an email alert
def mail_alerts(recipient, subject, message):

    # Create the full email message format
    email_message = f"Subject: {subject}\n From: {sender_email}\n To: {recipient}\n {message}\n"

    # Variable to store the email server connection
    server = None

    try:

        # Create a secure SSL connection to Gmail's SMTP server
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)

        # Identify ourselves to the email server
        server.ehlo()

        # Login using the sender email and Gmail app password
        server.login(sender_email, app_password)

        print("Successfully connected")

        # Send the email message
        server.sendmail(receiver_email, recipient, email_message)

        print("The message has been sent successfully!")

    except Exception as e:

        # Catch and display any errors during the process
        print(f"Error: {e}")

    finally:

        # Ensure the server connection is properly closed
        if server is None:
            print("Error! Server was not found.")
        else:
            server.quit()


# Run a test email if this script is executed directly
if __name__ == "__main__":
    mail_alerts(sender_email, "Test Message", "This is a test message please do not reply.")