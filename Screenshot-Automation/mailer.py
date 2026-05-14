import mimetypes
import os
import smtplib
from email.message import EmailMessage
from datetime import datetime


def _attach_inline_image(msg, image_path, cid_name):
    if not image_path or not os.path.isfile(image_path):
        return False

    guessed_type = mimetypes.guess_type(image_path)[0]
    maintype, subtype = guessed_type.split('/') if guessed_type else ('image', 'png')

    with open(image_path, 'rb') as img:
        img_data = img.read()

    msg.get_payload()[1].add_related(
        img_data,
        maintype=maintype,
        subtype=subtype,
        cid=f"<{cid_name}>"
    )
    return True


def _attach_file(msg, file_path, content_type=None):
    try:
        with open(file_path, 'rb') as f:
            file_data = f.read()
            file_name = os.path.basename(file_path)

        if content_type:
            maintype, subtype = content_type.split('/')
        else:
            guessed = mimetypes.guess_type(file_path)[0] or 'application/octet-stream'
            maintype, subtype = guessed.split('/')

        msg.add_attachment(
            file_data,
            maintype=maintype,
            subtype=subtype,
            filename=file_name
        )
        return True
    except Exception:
        return False


def send_report_email(config, image_path):
    """
    Sends an email with the report screenshot attached.
    """
    msg = EmailMessage()
    msg['Subject'] = f"Daily LP SLA Report for 8hr Profile - {datetime.now().strftime('%Y-%m-%d')}"
    msg['From'] = config.SENDER
    msg['To'] = config.RECEIVER
    msg['CC'] = config.CC

    text_content = (
        f"Hello Team,\n\n"
        f"Please find attached the SLA report for the 8-hour profile for Satnam, - {datetime.now().strftime('%B %d, %Y')}.\n\n"
        f"The 8hr LP SLA target has been achieved,\n\n"
        f"This is an automated notification from the Cuculus Automation system.\n\n"
        f"Best regards,\n"
        f"Cuculus Automation Team"
    )
    msg.set_content(text_content)

    html_content = (
        '<html><body style="font-family:Arial, sans-serif; color:#1a1a1a; line-height:1.5;">'
        '<p style="font-size:16px; margin:0 0 16px 0;">Hello Team,</p>'
        '<p style="font-size:14px; margin:0 0 16px 0;">Please find attached the SLA report for the 8-hour profile for Satnam, dated ' + datetime.now().strftime('%B %d, %Y') + '.</p>'
        '<p style="font-size:14px; margin:0 0 16px 0;">The 8hr LP SLA target has been achieved,</p>'
        '<p style="font-size:14px; margin:0 0 16px 0;">This is an automated notification from the Cuculus Automation system.</p>'
        '<p style="font-size:14px; margin:0 0 24px 0;">Best regards,<br />Cuculus Automation Team</p>'
        '</body></html>'
    )
    msg.add_alternative(html_content, subtype='html')

    if _attach_file(msg, image_path, content_type='image/png'):
        print(f"Attached report screenshot: {image_path}")

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(config.SENDER, config.SENDER_PASS)
            smtp.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")


def send_escalation_email(config, sla_value, image_path=None):
    """Sends an escalation email when SLA falls below threshold."""
    msg = EmailMessage()
    msg['Subject'] = f"Escalation: LP SLA below threshold ({sla_value}%) - {datetime.now().strftime('%Y-%m-%d')}"
    msg['From'] = config.SENDER
    msg['To'] = config.RECEIVER
    msg['CC'] = config.CC

    text_content = (
        f"Hello Team,\n\n"
        f"Please find attached the SLA report for the 8-hour profile for Satnam, dated {datetime.now().strftime('%B %d, %Y')}.\n\n"
        f"The 8hr LP SLA target has not been achieved because there was an issue with the 8hr Load Profile. We hope to resolve this soon.\n\n"
        f"This is an automated notification from the Cuculus Automation system.\n\n"
        f"Best regards,\n"
        f"Cuculus Automation Team"
    )
    msg.set_content(text_content)

    html_content = (
        '<html><body style="font-family:Arial, sans-serif; color:#1a1a1a; line-height:1.5;">'
        '<p style="font-size:16px; margin:0 0 16px 0;">Hello Team,</p>'
        '<p style="font-size:14px; margin:0 0 16px 0;">Please find attached the SLA report for the 8-hour profile for Satnam, dated ' + datetime.now().strftime('%B %d, %Y') + '.</p>'
        '<p style="font-size:14px; margin:0 0 16px 0;">The 8hr LP SLA target has not been achieved because there was an issue with the 8hr Load Profile. We hope to resolve this soon.</p>'
        '<p style="font-size:14px; margin:0 0 16px 0;">This is an automated notification from the Cuculus Automation system.</p>'
        '<p style="font-size:14px; margin:0 0 24px 0;">Best regards,<br />Cuculus Automation Team</p>'
        '</body></html>'
    )
    msg.add_alternative(html_content, subtype='html')

    if image_path:
        if _attach_file(msg, image_path, content_type='image/png'):
            print(f"Attached escalation screenshot: {image_path}")

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(config.SENDER, config.SENDER_PASS)
            smtp.send_message(msg)
        print("Escalation email sent successfully!")
    except Exception as e:
        print(f"Failed to send escalation email: {e}")