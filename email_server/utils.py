import os
import smtplib
import logging

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

from config import MAP_DATA
from email_server.log import log_data

load_dotenv()

def send_email(subject, to_email, html_body):
    smtp_server = os.getenv('CSP_SMTP_SERVER')
    smtp_port = os.getenv('CSP_SMTP_PORT')
    sender_email = os.getenv('CSP_SENDER_EMAIL')
    sender_password = os.getenv('CSP_SENDER_PASSWORD')

    msg = MIMEMultipart()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = to_email

    # Attach HTML body if provided
    if html_body:
        msg.attach(MIMEText(html_body, 'html'))

    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, to_email, msg.as_string())
        log_data(
            message='Email sent successfully',
            event_type='def send_email',
            log_level=logging.INFO,
            additional_context={'to_email': to_email, 'subject': subject}
        )
        return 'Email sent successfully'

    except Exception as e:
        log_data(message=f'Error sending email: {e}',event_type='def send_email',
            log_level=logging.ERROR,
            additional_context={'to_email': to_email, 'subject': subject}
        )
        return f'Error sending email: {e}'


def test_user_mapping(agent_id):
    try:
        agent_details = MAP_DATA.find_one({"agent_id": agent_id, "mapping_type": "agent_with_ds"})
        if not agent_details:
            return "Agent not found", 404
 
        agent_name = agent_details["agent_name"]
        agent_email = agent_details["agent_email"]
        ds_code = agent_details["ds_code"]
 
        ds_details = MAP_DATA.find_one({"ds_code": ds_code, "mapping_type": "ds_with_tm"})
        ds_name = ds_details["ds_name"]
        ds_email = ds_details["ds_email"]
        tm_name = ds_details["tm_name"]
        tm_email = ds_details["tm_email"]
 
        if tm_name == "VACANT":
            techperson_details = MAP_DATA.find_one({"ds_code": ds_code, "mapping_type": "ds_with_techperson"})
            techperson_name = techperson_details["techperson_name"]
            techperson_email = techperson_details["techperson_email"]
            sh_details = MAP_DATA.find_one({"techperson_name": techperson_name, "mapping_type": "techperson_with_sh"})
            sh_name = sh_details["sh_name"]
            sh_email = sh_details["sh_email"]
        else:
            sh_details = MAP_DATA.find_one({"tm_name": tm_name, "mapping_type": "tm_with_sh"})
            sh_name = sh_details["sh_name"]
            sh_email = sh_details["sh_email"]
 
        rm_details = MAP_DATA.find_one({"sh_name": sh_name, "mapping_type": "sh_with_rm"})
        rm_name = rm_details["rm_name"]
        rm_email = rm_details["rm_email"]
 
        result = {
            "agent_name": agent_name,
            "agent_email": agent_email,
            "ds_name": ds_name,
            "ds_email": ds_email,
            "sh_name": sh_name,
            "sh_email": sh_email,
            "rm_name": rm_name,
            "rm_email": rm_email
        }
        if tm_name != "VACANT":
            result["tm_name"] = tm_name
        else:
            result["techperson_name"] = techperson_name
       
        if tm_email != "VACANT":
            result["tm_email"] = tm_email
        else:
            result["techperson_email"] = techperson_email
        return result, 200

    except Exception as e:
        return str(e), 400
    