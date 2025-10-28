import ast
import logging

from bson import ObjectId
from flask import Flask
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta

from config import AGENT_PAYMENT_DATA, PARTNER_AGREEMENT, CSP_ACT_PEND_EMAIL_SUB_HEAD, CSP_CREA_PEND_EMAIL_SUB_HEAD, PARTNER_AGREEMENT_EXPIRY_DATA_SUB, PARTNER_AGREEMENT_RECIPIENTS, REMINDER_PART_PAYMENT_WEEKLY_SUB_HEAD, TM_USER
from config import PART_PAYMENT_DUE_SUB_AGENT, PART_PAYMENT_DUE_SUB_HEAD, PRODUCTS
from email_server.html_email_format.scheduler_html import PARTNER_AGREEMENT_EXPIRY_DATA_HTML, reminder_part_payment_weekly_html_head, reminder_payment_due_html_agent, reminder_payment_due_html_head
from email_server.html_email_format.scheduler_html import csp_activation_pending_html_head, csp_creation_pending_html_head
from email_server.log import log_data
from email_server.utils import send_email, test_user_mapping

app = Flask(__name__)


def schedule_daily_email_check():
    log_data(message="Initializing scheduler", event_type='schedule_daily_email_check', log_level=logging.INFO)
    scheduler = BackgroundScheduler()
    scheduler.add_job(func = reminder_partner_agreement_expiry_date, trigger="cron", hour=11, minute=35)               # daily hitting for 11.10 Am
    scheduler.add_job(func = reminder_part_payment_due_date, trigger="cron", hour=10, minute=30)                       # daily hitting for 10.30 Am
    scheduler.add_job(func = reminder_pending_part_payment, trigger="cron", day_of_week='mon', hour=10, minute=0)      # weekly every monday hitting for 10 Am
    scheduler.add_job(func = csp_creation_pending, trigger="cron", day_of_week='mon', hour=11, minute=0)               # weekly every monday hitting for 11 Am
    scheduler.add_job(func = csp_activation_pending, trigger="cron", day_of_week='mon', hour=10, minute=45)            # weekly every monday hitting for 11.30 Am
    scheduler.start()
    log_data(message="Scheduler started and job", event_type='schedule_daily_email_check', log_level=logging.INFO)



# reminder mail if part payment is pending to  (sh/rm)
def reminder_pending_part_payment():

    with app.app_context():
        log_data(message="Weekly part payment reminder started", event_type='/scheduler_weekly/reminder_part_payment', log_level=logging.INFO)

        agent_data = AGENT_PAYMENT_DATA.find({
            "payment_details.installment_2.payment_status": {"$eq": "successful"}
        })

        ''' 
        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            log_data(message="map_data is error", event_type='/scheduler_weekly/reminder_part_payment', log_level=logging.ERROR)
        '''

        recipients = [
            {'email': "@gmail.com", 'name': "Ajithhh"},                       #SH
            {'email': "@.com", 'name': "kumarrr"},                 #RM
        ]

        for detail in agent_data:
            customer_details = detail.get('customer_details', {})
            payment_details = detail.get('payment_details.installment_2', {})

            for recipient in recipients:
                html_body = reminder_part_payment_weekly_html_head(recipient['name'], customer_details, payment_details)
                try:
                    send_email(REMINDER_PART_PAYMENT_WEEKLY_SUB_HEAD, recipient['email'], html_body)
                    log_data(message=f"Reminder email sent to {recipient['name']} ({recipient['email']})", 
                             event_type='/scheduler_weekly/reminder_part_payment', log_level=logging.INFO)

                except Exception as e:
                    log_data(message=f"Failed to send reminder email to {recipient['name']} ({recipient['email']}): {e}", 
                             event_type='/scheduler_weekly/reminder_part_payment', log_level=logging.ERROR)


# reminder mail 15 days prior to due date  (tm/sh/rm/agent)
def reminder_part_payment_due_date():
    with app.app_context():
        log_data(message="Daily due date reminder check started", event_type='/scheduler/reminder_part_payment_due_date', log_level=logging.INFO)

        agent_data = AGENT_PAYMENT_DATA.find({
            "payment_details.installment_2.payment_status": {"$ne": "successful"}
        })

        for detail in agent_data:
            customer_details = detail.get('customer_details', {})
            payment_details = detail.get('payment_details.installment_2', {})
            created_by = detail.get('created_by', {})
            due_date_str = payment_details.get("due_date", None)

            admin_data = TM_USER.find_one({'_id': ObjectId(created_by.get('user_id')), 'user_type': created_by.get('user_type')})

            if due_date_str:
                try:
                    due_date = datetime.strptime(due_date_str, '%d-%m-%Y').date()
                    reminder_due_date(due_date, customer_details, payment_details, admin_data)
                except ValueError as ve:
                    log_data(message=f"Invalid due date format for agent {customer_details.get('order_bill_name', 'Unknown')}: {str(ve)}",
                             event_type='/scheduler/reminder_part_payment_due_date', log_level=logging.ERROR)


def reminder_due_date(due_date, customer_details, payment_details, admin_data):
    agent_name = customer_details.get("order_bill_name", "")
    agent_email = customer_details.get("customer_email", "")
    admin_name = admin_data.get('username', '')
    admin_email = admin_data.get('emailid', '')


    reminder_days = [15, 10, 7] + list(range(7, 0, -1))
    for days_prior in reminder_days:
        reminder_date = due_date - timedelta(days=days_prior)
        if reminder_date >= datetime.now().date():
            try:

                agent_subject = PART_PAYMENT_DUE_SUB_AGENT(due_date)
                agent_html_body = reminder_payment_due_html_agent(agent_name, payment_details, due_date)
                send_email(agent_subject, agent_email, agent_html_body)

                head_subject = PART_PAYMENT_DUE_SUB_HEAD(agent_name, due_date)
                head_html_body = reminder_payment_due_html_head(admin_name, payment_details, due_date)
                send_email(head_subject, admin_email, head_html_body)
                
                log_data(message=f"Reminder email sent to {admin_name} ({admin_email})", 
                            event_type='/scheduler/reminder_part_payment_due_date', log_level=logging.INFO)

            except Exception as e:
                log_data(message=f"Failed to send reminder email to {admin_name} ({admin_email}): {e}", 
                         event_type='/scheduler/reminder_part_payment_due_date', log_level=logging.ERROR)


# <<<-----------------------------------------------  Csp scheduler ------------------------------------------------------->>>

# CSP code activation pending emaill send to weekly ( ops/tm/sh  )
def csp_creation_pending():
    try:

        csp_pending_list = AGENT_PAYMENT_DATA.find({'status' : "approved", 'csp_code_creation' : False })

        for data in csp_pending_list:
            map_data, status_code = test_user_mapping(data.get("user_id"))
            if status_code != 200:
                log_data(message="map_data is error", event_type='/scheduler/reminder_part_payment', log_level=logging.ERROR)

            recipients = [
                {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
                {'email': map_data['sh_email'], 'name': map_data['sh_name']},
                # {'email': map_data['rm_email'], 'name': map_data['rm_name']},
            ]

            for recipient in recipients:
                agent_data = AGENT_PAYMENT_DATA.find({'_id' : ObjectId(data.get("user_id"))})
                bank_details = PRODUCTS.find({'_id' : ObjectId(data.get("product_id"))})
                html_body = csp_creation_pending_html_head(agent_data, recipient['name'], bank_details.get('display_name', ''))
                send_email(CSP_CREA_PEND_EMAIL_SUB_HEAD, recipient['email'], html_body)
                log_data(message=f"Reminder email sent to {recipient['name']} ({recipient['email']})", 
                            event_type='/scheduler_weekly/csp_creation_pending', log_level=logging.INFO)

    
    except Exception as e:
        log_data(message= {'error': str(e)}, event_type='/scheduler_weekly/csp_creation_pending', log_level=logging.ERROR)
    

# CSP code activation pending emaill send to weekly ( ops/tm/sh  )
def csp_activation_pending():
    try:
        csp_pending_list = AGENT_PAYMENT_DATA.find({'csp_code_status' : "Code created", 'csp_code_creation' : True })

        for data in csp_pending_list:
            map_data, status_code = test_user_mapping(data.get("user_id"))
            if status_code != 200:
                log_data(message="map_data is error", event_type='/scheduler/csp_activation_pending', log_level=logging.ERROR)

            recipients = [
                {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
                {'email': map_data['sh_email'], 'name': map_data['sh_name']},
                # {'email': map_data['rm_email'], 'name': map_data['rm_name']},
            ]

            for recipient in recipients: 
                agent_data = AGENT_PAYMENT_DATA.find({'_id' : ObjectId(data.get("user_id"))})
                bank_details = PRODUCTS.find({'_id' : ObjectId(data.get("product_id"))})
                html_body = csp_activation_pending_html_head(agent_data, recipient['name'], bank_details.get('display_name', ''))
                
                send_email(CSP_ACT_PEND_EMAIL_SUB_HEAD, recipient['email'], html_body)
                log_data(message=f"Reminder email sent to {recipient['name']} ({recipient['email']})", 
                            event_type='/scheduler_weekly/csp_activation_pending', log_level=logging.INFO)

    except Exception as e:
        log_data(message= {'error': str(e)}, event_type='/scheduler_weekly/csp_activation_pending', log_level=logging.ERROR)

# <<<----------------------------------------------- Partner - Agreement  ------------------------------------------------------->>>

def reminder_partner_agreement_expiry_date():
    with app.app_context():
        try:
            log_data(message="Daily due date reminder check started", event_type='/scheduler/reminder_partner_agreement_expiry_date', log_level=logging.INFO)

            data_list = list(PARTNER_AGREEMENT.find({}))
            for data in data_list:
                expiry_date = data.get('expiry_date')

                if expiry_date:
                    try:
                        expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
                        reminder_expiry_date(expiry_date, data)
                    
                    except ValueError as ve:
                        log_data(message=f"Invalid due date format for partner_id: {data.get('_id', '')},expiry_date: {data.get('expiry_date')}, error: {str(ve)}",
                                event_type='/scheduler/reminder_partner_agreement_renew_date', log_level=logging.ERROR)
                        
        except Exception as e:
                log_data(message=f"error: {e}", event_type='/scheduler/reminder_partner_agreement_expiry_date', log_level=logging.ERROR)
                

def reminder_expiry_date(expiry_date, data):
    # reminder_days = [90, 60, 45, 30, 15] + list(range(10, 0, -1))
    reminder_days = [90, 60, 45, 30] + list(range(10, 0, -1))

    for days_prior in reminder_days:
        reminder_date = expiry_date - timedelta(days=days_prior)
        if reminder_date == datetime.now().date():
            recipients = PARTNER_AGREEMENT_RECIPIENTS

            try:
                if isinstance(recipients, str):
                    recipients = ast.literal_eval(recipients)

                for recipient in recipients:
                    head_subject = PARTNER_AGREEMENT_EXPIRY_DATA_SUB

                    head_html_body = PARTNER_AGREEMENT_EXPIRY_DATA_HTML(recipient['name'], data)
                    send_email(head_subject, recipient['email'], head_html_body)
                    log_data(message=f"Reminder email sent to {recipient['name']}, ({recipient['email']}), partner_id: {data.get('_id', '')}", 
                                event_type='/scheduler/reminder_expiry_date', log_level=logging.INFO)

            except Exception as e:
                log_data(message=f"Failed to send reminder email to recipients: {recipients}), error : {e}", 
                         event_type='/scheduler/reminder_expiry_date', log_level=logging.ERROR)
