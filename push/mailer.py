# push/mailer.py

import yagmail
from utils.config import SENDER_EMAIL, APP_PASSWORD, RECEIVER_EMAILS

def send_email_report(subject, html_file_path,recipients):
    try:
        yag = yagmail.SMTP(SENDER_EMAIL, APP_PASSWORD)
        for recipient in recipients:
            yag.send(
                to=recipient,
                subject=subject,
                contents="Hi, here is your GPT option flow report.",
                attachments=html_file_path
            )
            print(f"✅ Email sent to: {recipient}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
