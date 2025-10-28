import logging
from flask import Blueprint, jsonify, request

from config import DEBOARDING_CUSTOMER_NUMBER
from email_server.html_email_format.deboarding import deboarding_approved_mail_agent_admin_html, deboarding_approved_mail_agent_ds_html, deboarding_approved_mail_agent_html, deboarding_rejected_mail_agent_html
from email_server.log import log_data
from email_server.utils import send_email


deboard_bp = Blueprint('deboard_bp', __name__)


# Mail to Agent after rejection of deboarding request
@deboard_bp.route('/deboard/rejected/agent', methods=['POST'])
def deboard_rejected_agent():
    try:
        data = request.get_json()
        agent_name    = data.get('agent_name')
        agent_email   = data.get('agent_email')
        admin_name    = data.get('admin_name')
        admin_type    = data.get('admin_type')
        reject_reason = data.get('reject_reason')

        DEBOARDING_AGENT_SUB = f"Agent Deboarding Notification {agent_name}"
        agent_html_body = deboarding_rejected_mail_agent_html(agent_name, admin_name, reject_reason, admin_type, DEBOARDING_CUSTOMER_NUMBER)
        send_email(DEBOARDING_AGENT_SUB, agent_email, agent_html_body)
        
        log_data(
            message=f"Deboarding reject mail sent agent. name : {agent_name}, Email: {agent_email}, admin user: {admin_name}, admin type: {admin_type}",
            event_type='/deboard/rejected/agent',
            log_level=logging.INFO
        )
        return jsonify({'message': 'Deboarding Email sent successfully!'}), 200

    except Exception as e:
        log_data(message=f"Error in deboarding reject email: {str(e)}", event_type='/deboard/rejected/agent', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500
    

# Mail to Agent after approved of deboarding request
@deboard_bp.route('/deboard/approved/agent', methods=['POST'])
def deboard_approved_agent():
    try:
        data = request.get_json()
        agent_name    = data.get('agent_name')
        agent_email   = data.get('agent_email')
        admin_name    = data.get('admin_name')
        admin_type    = data.get('admin_type')

        DEBOARDING_AGENT_SUB = f"Agent Deboarding Notification {agent_name}"
        agent_html_body = deboarding_approved_mail_agent_html(agent_name, admin_name, admin_type, DEBOARDING_CUSTOMER_NUMBER)
        send_email(DEBOARDING_AGENT_SUB, agent_email, agent_html_body)
        
        log_data(
            message=f"Deboarding approved mail sent agent. name : {agent_name}, Email: {agent_email}, admin user: {admin_name}, admin type: {admin_type}",
            event_type='/deboard/approved/agent',
            log_level=logging.INFO
        )
        return jsonify({'message': 'Email sent successfully!'}), 200

    except Exception as e:
        log_data(message=f"Error in CSO approval email: {str(e)}", event_type='/cso/ds/approved', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# Mail to Agent after approved of deboarding request sent admin's email
@deboard_bp.route('/deboard/approved/admin', methods=['POST'])
def deboard_approved_admin():
    try:
        data = request.get_json()
        log_data(message=f"Deboarding approved request received. Data: {data}", event_type='/deboard/approved/admin', log_level=logging.INFO)

        ds_email = data.get('ds_email')
        ds_name = data.get('ds_name')

        tm_name, tm_email = data.get('tm_name'), data.get('tm_email')
        rm_name, rm_email = data.get('rm_name'), data.get('rm_email')
        sh_name, sh_email = data.get('sh_name'), data.get('sh_email')
        ft_name, ft_email = data.get('ft_name'), data.get('ft_email')

        agent_data = data.get('agent_data', {})
        agent_name = agent_data.get('agent_name')
        agent_code = agent_data.get('agent_code')
        agent_mobile = agent_data.get('agent_mobile')
        agent_state = agent_data.get('agent_state')
        agent_district = agent_data.get('agent_district')

        if not all([ds_email, agent_name, agent_code]):
            return jsonify({'error': 'Missing required fields (ds_email, agent_name, agent_code)'}), 400

        subject = f"Agent Deboarding Notification {agent_name}"

        ds_html_body = deboarding_approved_mail_agent_ds_html(ds_name, agent_name, agent_code, agent_mobile, agent_state, agent_district, DEBOARDING_CUSTOMER_NUMBER)
        send_email(subject, ds_email, ds_html_body)

        admin_html_body = deboarding_approved_mail_agent_admin_html(agent_name, agent_code, ds_name, tm_name, sh_name, rm_name, ft_name)

        admin_recipients = [
            (sh_email, 'SH'), (tm_email, 'TM'), (rm_email, 'RM'), (ft_email, 'FT')
        ]

        for email, role in admin_recipients:
            if email:
                send_email(subject, email, admin_html_body)
                log_data(message=f"Deboarding approved mail sent to {role}", event_type='/deboard/approved/admin', log_level=logging.INFO)

        log_data(message="All deboarding approval emails sent successfully.", event_type='/deboard/approved/admin', log_level=logging.INFO)
        return jsonify({'message': 'Emails sent successfully!'}), 200

    except Exception as e:
        log_data(message=f"Error in CSO approval email: {str(e)}", event_type='/deboard/approved/admin', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


