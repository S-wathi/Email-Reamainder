import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import time
import tkinter as tk
from tkinter import messagebox

def send_email(subject, body, to_email):
    from_email = 'youremail@example.com'
    from_password = 'yourpassword'

    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(from_email, from_password)
    server.sendmail(from_email, to_email, msg.as_string())
    server.quit()

def show_alert(message):
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    messagebox.showinfo("Email Reminder Alert", message)
    root.destroy()

def reminder():
    reminder_time = "09:00"
    current_time = datetime.now().strftime("%H:%M")

    if current_time == reminder_time:
        send_email(
            subject="Morning Reminder",
            body="Don't forget to attend the daily meeting!",
            to_email="recipient@example.com"
        )
        show_alert("Reminder sent successfully! Check your email.")

while True:
    reminder()
    time.sleep(60)
