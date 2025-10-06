import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Set up email details
from_email = "youremail@gmail.com"
to_email = "targetemail@example.com"
subject = "Your account has been compromised!"

# Craft phishing email
body = """
Dear user,

We have detected suspicious activity on your account. Please click on the link below to secure your account:

http://phishingsite.com/secure_account

Best regards,
Your Security Team
"""

msg = MIMEMultipart()
msg['From'] = from_email
msg['To'] = to_email
msg['Subject'] = subject
msg.attach(MIMEText(body, 'plain'))

# Sending email
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(from_email, "yourpassword")
server.sendmail(from_email, to_email, msg.as_string())
server.quit()

print("Phishing email sent.")
