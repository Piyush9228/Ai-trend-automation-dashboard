import win32com.client
from config import EMAIL_TO, EMAIL_SUBJECT

def send_email(file_path):
    outlook = win32com.client.Dispatch("Outlook.Application")
    mail = outlook.CreateItem(0)

    mail.To = EMAIL_TO
    mail.Subject = EMAIL_SUBJECT
    mail.Body = "Attached is today's AI Twitter report."

    mail.Attachments.Add(file_path)
    mail.Send()