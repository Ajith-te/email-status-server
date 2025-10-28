import logging
from flask import Blueprint, jsonify, request

from config import AGENT_PRODUCT_PENDING_EMAIL_SUB_HEAD, BRANDING_PENDING_REMINDER_EMAIL_SUB_HEAD, KIOSK_REQUEST_PENDING_EMAIL_SUB_HEAD, KYC_APPROVED_EMAIL_SUB_AGENT, KYC_APPROVED_EMAIL_SUB_HEAD, KYC_PENDING_EMAIL_SUB_HEAD, SIGN_ON_PAYMENT_EMAIL_SUB_HEAD, VKYC_LINK
from config import AGENT_CODE_CREATION_EMAIL_SUB_AGENT, AGENT_CODE_CREATION_EMAIL_SUB_HEAD, AGENT_PRODUCT_APPROVED_EMAIL_SUB_AGENT, AGENT_PRODUCT_APPROVED_EMAIL_SUB_HEAD, SIGN_ON_PAYMENT_EMAIL_SUB_AGENT
from email_server.html_email_format.product_format import Sign_on_payment_email_agent, Sign_on_payment_email_head, agent_code_creation_html_agent, agent_code_creation_html_head, agent_product_approved_html_agent, branding_pending_reminder_html
from email_server.html_email_format.product_format import  agent_product_approved_html_head, agent_product_pending_html_head, kiosk_request_pendin_html_head, kyc_approved_email_agent, kyc_approved_email_head, kyc_pending_email_head

from email_server.log import log_data
from email_server.utils import  send_email, test_user_mapping

pro_bp = Blueprint('product', __name__)


# Sign on payment success: email to ( tm/sh/rm/agent )
@pro_bp.route('/agent/Sign_on/payment', methods=['POST'])
def Sign_on_payment():
    try:
        data = request.get_json()
        if not data.get('bank_name') or not data.get('user_id') or not data.get('agent_location'):
            return "bank name, agent id, and agent location are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
            {'email': map_data['rm_email'], 'name': map_data['rm_name']},
            {'email': map_data['ds_email'], 'name': map_data['ds_name']}
        ]

        agent_html_body = Sign_on_payment_email_agent(data['bank_name'], map_data['agent_name'], data['agent_location'])
        send_email(SIGN_ON_PAYMENT_EMAIL_SUB_AGENT, map_data['agent_email'], agent_html_body)

        log_data(message= f"Sign on payment success email sent successfully to Agent {map_data['agent_email'], map_data['agent_name']}", 
                     event_type='/agent/Sign_on/payment', log_level=logging.INFO)

        for recipient in recipients:
            html_body = Sign_on_payment_email_head(recipient['name'], map_data['agent_name'], data['bank_name'], data['agent_location'])
            send_email(SIGN_ON_PAYMENT_EMAIL_SUB_HEAD, recipient['email'],html_body)

            log_data(message= f"Sign on payment success email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/Sign_on/payment', log_level=logging.INFO)
            
        return jsonify({'message': 'Sign on payment success email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/Sign_on/payment', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# KYC pending after Kiosk Approveed ( ops )
@pro_bp.route('/agent/kyc/pending', methods=['POST'])
def kyc_pending_email():
    try:
        data = request.get_json()
        if not data.get('bank_name') or not data.get('user_id') or not data.get('agent_location'):
            return "bank name, agent id, and agent location are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
            {'email': map_data['rm_email'], 'name': map_data['rm_name']},
            {'email': map_data['ds_email'], 'name': map_data['ds_name']}
        ]

        for recipient in recipients:
            html_body = kyc_pending_email_head(recipient['name'], map_data['agent_name'], data['bank_name'], data['agent_location'])
            send_email(KYC_PENDING_EMAIL_SUB_HEAD, recipient['email'],html_body)

            log_data(message= f"Kiosk Approved email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/kyc/pending', log_level=logging.INFO)
        
        return jsonify({'message': 'Kiosk Approved email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/kyc/pending', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500
  

# KYC Approved by OPS  (agent/tm/sh/ops)
@pro_bp.route('/agent/kyc/approved', methods=['POST'])
def kyc_approved_email():
    try:
        data = request.get_json()
        if not data.get('user_id') or not data.get('agent_code'):
            return "Agent id, Agent code are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
            # {'email': map_data['rm_email'], 'name': map_data['rm_name']},
        ]

        agent_html_body = kyc_approved_email_agent(data['bank_name'], map_data['agent_name'], data['agent_location'])
        send_email(KYC_APPROVED_EMAIL_SUB_AGENT, map_data['agent_email'], agent_html_body)

        log_data(message= f"KYC Approved email sent successfully to Agent {map_data['agent_email'], map_data['agent_name']}", 
                     event_type='/agent/kyc/approved', log_level=logging.INFO)

        for recipient in recipients:
            html_body = kyc_approved_email_head(recipient['name'], map_data['agent_name'], data['agent_code'])
            send_email(KYC_APPROVED_EMAIL_SUB_HEAD, recipient['email'], html_body)

            log_data(message= f"KYC Approved email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/kyc/approved', log_level=logging.INFO)

        return jsonify({'message': 'KYC Approved email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/kyc/approved', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# agent product request : if pending reminder mail to ( tm/sh )
@pro_bp.route('/agent/product/pending', methods=['POST'])
def agent_product_request():
    try:
        data = request.get_json()
        if not data.get('user_id') or not data.get('agent_code'):
            return "Agent id, Agent code are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
        ]

        for recipient in recipients:
            html_body = agent_product_pending_html_head(recipient['name'], map_data['agent_name'], data['bank_name'], data['agent_location'])
            send_email(AGENT_PRODUCT_PENDING_EMAIL_SUB_HEAD, recipient['email'],html_body)
            
            log_data(message= f"agent product request pending email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/product/pending', log_level=logging.INFO)
        
        return jsonify({'message': 'agent product request pending email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/product/pending', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# agent product request: if approved mail to user agent/tm/sh/ops/
@pro_bp.route('/agent/product/approved', methods=['POST'])
def agent_product_approved():
    try:
        data = request.get_json()
        if not data.get('user_id') or not data.get('agent_code'):
            return "Agent id, Agent code are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
            {'email': map_data['ops_email'], 'name': map_data['ops_name']},
        ]

        agent_html_body = agent_product_approved_html_agent(data['bank_name'], map_data['agent_name'], data['agent_location'])
        send_email(AGENT_PRODUCT_APPROVED_EMAIL_SUB_AGENT, map_data['agent_email'], agent_html_body)
        
        log_data(message= f"agent product request approved email sent successfully to Agent {map_data['agent_email'], map_data['agent_name']}", 
                     event_type='/agent/product/approved', log_level=logging.INFO)

        for recipient in recipients:
            html_body = agent_product_approved_html_head(recipient['name'], map_data['agent_name'], data['bank_name'], data['agent_location'])
            send_email(AGENT_PRODUCT_APPROVED_EMAIL_SUB_HEAD, recipient['email'],html_body)
            
            log_data(message= f"agent product request approved email sent successfully to Head{recipient['email'], recipient['name']}", 
                     event_type='/agent/product/approved', log_level=logging.INFO)
            
        return jsonify({'message': 'agent product request approved email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/product/approved', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# <<<----------------------------------------    Agent-code // kiosk request pending  --------------------------------------- >>>  
#           
# Agent code creation : Email to ( Agent/tm/sh/rm/ops )
@pro_bp.route('/agent/code/creation', methods=['POST'])
def agent_code_creation_email():
    try:
        data = request.get_json()
        if not data.get('user_id') or not data.get('agent_code'):
            return "Agent id, Agent code are mandatory", 400
        
        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code
        
        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
            # {'email': map_data['rm_email'], 'name': map_data['rm_name']},
        ]
        
        agent_html_body = agent_code_creation_html_agent(data['bank_name'], map_data['agent_name'], data['agent_location'])
        send_email(AGENT_CODE_CREATION_EMAIL_SUB_AGENT, map_data['agent_email'], agent_html_body)
        
        log_data(message= f"Agent code creation email sent successfully to Agent : { map_data['agent_email'], map_data['agent_name']}", 
                     event_type='/agent/code/creation', log_level=logging.INFO)
        

        for recipient in recipients:
            html_body = agent_code_creation_html_head(recipient['name'], map_data['agent_name'], data['bank_name'], data['agent_location'])
            send_email(AGENT_CODE_CREATION_EMAIL_SUB_HEAD, recipient['email'],html_body)
            
            log_data(message= f"Agent code creation email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/code/creation', log_level=logging.INFO)
        
        return jsonify({'message': 'Agent code creation email sent successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/agent/code/creation', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# kiosk request pending  ( tm/sh )
@pro_bp.route('/kiosk/request/pending', methods=['POST'])
def kiosk_request_pending():
    try:
        data = request.get_json()
        if not data.get('user_id') or not data.get('agent_code'):
            return "Agent id, Agent code are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
        ]

        for recipient in recipients:
            html_body = kiosk_request_pendin_html_head(recipient['name'], map_data['agent_name'], data['bank_name'], data['agent_location'])
            send_email(KIOSK_REQUEST_PENDING_EMAIL_SUB_HEAD, recipient['email'],html_body)
            
            log_data(message= f"kiosk request pending email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/kiosk/request/pending', log_level=logging.INFO)
        
        return jsonify({'message': 'kiosk request pending email sent successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/kiosk/request/pending', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# kiosk request pending  ( tm/sh )
@pro_bp.route('/branding/pending', methods=['POST'])
def branding_without_pending():
    try:
        data = request.get_json()
        if ['agent_name', 'agent_email'] in data:
            return "Agent name, user email are mandatory", 400

        html_body = branding_pending_reminder_html(data['name'])
        send_email(BRANDING_PENDING_REMINDER_EMAIL_SUB_HEAD, data['agent_email'],html_body)
        log_data(message = f"Branding pending reminder email sent successfully!. {data}", 
                    event_type='/branding/pending', log_level=logging.INFO)
    
        return jsonify({'message': 'Branding pending reminder email sent successfully!'}), 200

    except Exception as e:
        log_data(message = str(e), event_type='/branding/pending', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500
