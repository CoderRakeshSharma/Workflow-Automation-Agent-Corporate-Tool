import smtplib
from email.mime.text import MIMEText

def send_email(sender_email, sender_password, receiver_email, subject, report):

    # 🔥 Convert report to HTML
    body = f"""
    <h2>📊 Automated Data Report</h2>
    <pre>{report}</pre>
    """

    msg = MIMEText(body, "html")   # 👈 IMPORTANT CHANGE
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()

        print("✅ Email sent successfully!")

    except Exception as e:
        print("❌ Error sending email:", e)