import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import date
from dotenv import load_dotenv
import os

load_dotenv()

SENDER_EMAIL = "sender@email.com"
RECIEVER_EMAIL = "reciever@email.com"
PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

def send_mail(content):
    # Sender and Receiver
    sender_email = SENDER_EMAIL
    receiver_email = RECIEVER_EMAIL
    password = PASSWORD  # Use an App Password, not your Gmail password

    # Email Content
    
    subject = f"📊 AI Industry Update – {date.today().strftime("%#d %B - %Y")
}"
    body = f"""\
    <h2> Hi there</h2>,

    {content}  
    
    <h2>Best regards,</h2>
    <h2>Your AI Assistant</h2>
    """

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(MIMEText(content, "html"))

    try:
        # Sending Email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        print("Email sent successfully!")
    except Exception as e:
        print("Error occurred : \n" + e)

