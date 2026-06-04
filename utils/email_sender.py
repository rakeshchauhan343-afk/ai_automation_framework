import os
import smtplib

from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

sender_email = os.getenv(
    "EMAIL_USER"
)

sender_password = os.getenv(
    "EMAIL_PASSWORD"
)


def send_email_report(
    passed,
    failed
):

    receiver_email = sender_email

    subject = "Automation Test Execution Report"

    body = f"""
Execution Summary

Passed Tests : {passed}

Failed Tests : {failed}
"""

    message = MIMEMultipart()

    message["From"] = sender_email

    message["To"] = receiver_email

    message["Subject"] = subject

    message.attach(
        MIMEText(
            body,
            "plain"
        )
    )

    server = smtplib.SMTP(
        "smtp.gmail.com",
        587
    )

    server.starttls()

    server.login(
        sender_email,
        sender_password
    )

    server.sendmail(
        sender_email,
        receiver_email,
        message.as_string()
    )

    server.quit()

    print(
        "Email Sent Successfully"
    )