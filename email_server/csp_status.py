import ast
import logging

from config import CSP_ACT_EMAIL_SUB_AGENT, CSP_ACT_EMAIL_SUB_HEAD, CSP_PEND_EMAIL_SUB_AGENT, CSP_PEND_EMAIL_SUB_HEAD, TERMINAL_MAP_EMAIL_SUB_HEAD, TRAINING_TEAM_RECIPIENTS, TRAINING_TEAM_SUB, WELCOME_CALL_TEAM_RECIPIENTS, WELCOME_CALL_TEAM_SUB
from email_server.html_email_format.csp_format import  csp_activated_email_agent, csp_activated_email_head, csp_active_email_call_center, csp_active_email_training_team, csp_created_email_agent, csp_created_email_head, terminal_map_email_head
from email_server.log import log_data
from email_server.utils import  send_email, test_user_mapping

from flask import Blueprint, jsonify, request


# Create a Blueprint instance
csp_bp = Blueprint('csp_code', __name__)


# code creation mail to ( ops,tm,sh,agent )
@csp_bp.route('/agent/csp/created', methods=['POST'])
def csp_created():
    try:
        data = request.get_json()
        if not all([data.get('user_id'), data.get('agent_code'), data.get('agent_name'), data.get('csp_code'), data.get('bank_name')]):
            return "User id, Agent name, CSP code, Agent code, and bank name are mandatory", 400
        
        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            log_data(message = {'error': map_data}, event_type='/agent/csp/created', log_level=logging.ERROR)
            return jsonify({'error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']},
            {'email': map_data['rm_email'], 'name': map_data['rm_name']},
            {'email': map_data['ds_email'], 'name': map_data['ds_name']}
        ]

        for recipient in recipients:
            html_body = csp_created_email_head(data, recipient['name'])
            send_email(CSP_PEND_EMAIL_SUB_HEAD, recipient['email'], html_body)

            log_data(message= f"CSP Created email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/csp/created', log_level=logging.INFO)
            
        agent_html_body = csp_created_email_agent(data)
        send_email(CSP_PEND_EMAIL_SUB_AGENT, map_data['agent_email'], agent_html_body)
        
        log_data(message= f"CSP Activated email sent successfully to Agent {recipient['email'], recipient['name']}", 
                     event_type='/agent/csp/activated', log_level=logging.INFO)

        return jsonify({'message': 'CSP Created email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/csp/created', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# code activation mail to ( ops,tm,sh,agent )
@csp_bp.route('/agent/csp/activated', methods=['POST'])
def csp_activated():
    try:
        data = request.get_json()
        required_fields = ['user_id', 'agent_code', 'agent_name', 'csp_code', 'bank_name']
        if not all(data.get(field) for field in required_fields):
            return "Agent id, Agent name, Agent code, CSP code, and bank name are mandatory", 400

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
            html_body = csp_activated_email_head(data, recipient['name'])
            send_email(CSP_ACT_EMAIL_SUB_HEAD, recipient['email'], html_body)
            
            log_data(message= f"CSP Activated email sent successfully to Head {recipient['email'], recipient['name']}", 
                     event_type='/agent/csp/activated', log_level=logging.INFO)

        agent_html_body = csp_activated_email_agent(data)
        send_email(CSP_ACT_EMAIL_SUB_AGENT, map_data['agent_email'], agent_html_body)
        
        log_data(message= f"CSP Activated email sent successfully to Agent {recipient['email'], recipient['name']}", 
                     event_type='/agent/csp/activated', log_level=logging.INFO)

        return jsonify({'message': 'CSP Activated email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/agent/csp/activated', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


#  CSP code terminal mapping sent tm/field
@csp_bp.route('/agent/csp/terminal', methods=['POST'])
def terminal_mapping():
    try:
        data = request.get_json()
        required_fields = ['user_id', 'agent_code', 'agent_name', 'csp_code', 'bank_name', 'terminal_id']
        if not all(data.get(field) for field in required_fields):
            return "Agent id, Agent name, Agent code, CSP code, and bank name are mandatory", 400

        map_data, status_code = test_user_mapping(data.get("user_id"))
        if status_code != 200:
            return jsonify({'Error': map_data}), status_code

        recipients = [
            {'email': map_data['techperson_email'], 'name': map_data['techperson_name']},
            {'email': map_data['sh_email'], 'name': map_data['sh_name']}
        ]
        
        for recipient in recipients:
            html_body = terminal_map_email_head(data, recipient['name'])
            send_email(TERMINAL_MAP_EMAIL_SUB_HEAD, recipient['email'], html_body)

            log_data(message= f"Terminal mapping email sent successfully to Head {recipient['email'], recipient['name']}", 
                        event_type='/user/csp/terminal', log_level=logging.INFO)

        return jsonify({'message': 'Terminal mapping email sent successfully!'})

    except Exception as e:
        log_data(message=str(e), event_type='/user/csp/terminal', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# code activation mail to (Call Center Team, Training Team)
@csp_bp.route('/csp/welcome_call_training_team', methods=['POST'])
def csp_welcome_call_training_team():
    try:
        data = request.get_json()
        required_fields = ['agent_email', 'agent_code', 'agent_name', 'agent_mobile', 'location', 'onboarding_date']
        if not all(data.get(field) for field in required_fields):
            return "Agent id, Agent name, Agent code, and bank name are mandatory", 400
        
        agent_name   = data.get('agent_name')
        agent_code   = data.get('agent_code')
        agent_email  = data.get('agent_email') 
        agent_mobile = data.get('agent_mobile')
        location     = data.get('location')
        onboarding_date = data.get('onboarding_date')
        
        head_subject = WELCOME_CALL_TEAM_SUB
        head_html_body = csp_active_email_call_center(agent_name, agent_code, agent_email, agent_mobile, location, onboarding_date)
        send_email(head_subject, WELCOME_CALL_TEAM_RECIPIENTS, head_html_body)
        log_data(message=f"Training team email sent to Call Center Team: {WELCOME_CALL_TEAM_RECIPIENTS})", 
                    event_type='/csp/welcome_call_training_team', log_level=logging.INFO)
        
        head_subject = TRAINING_TEAM_SUB
        head_html_body = csp_active_email_training_team(agent_name, agent_code, agent_email, agent_mobile, location, onboarding_date)
        send_email(head_subject, TRAINING_TEAM_RECIPIENTS, head_html_body)
        log_data(message=f"Call center team email sent to Training Team: {TRAINING_TEAM_RECIPIENTS}", 
                    event_type='/csp/welcome_call_training_team', log_level=logging.INFO)

        return jsonify({'message': 'Email sent training team and call center successfully'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/csp/welcome_call_training_team', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500
    