from flask import Blueprint, jsonify, request
import logging

from config import DS_CSO_APPROVED_SUB_ADMINS, DS_CSO_APPROVED_SUB_DS, DS_CSO_REJECTED_SUB_ADMINS, DS_CSO_REJECTED_SUB_DS, DS_CSO_REJECTED_SUB_TM, DS_GM_APPROVED_SUB_DS, DS_GM_REJECTED_SUB_DS, DS_GM_REJECTED_SUB_TM, DS_OPS_REJECTED_SUB_DS, DS_OPS_REJECTED_SUB_DS_REFUND, DS_OPS_REJECTED_SUB_TM, FOS_ADMIN_REJECTED_SUB_TO_DS, FOS_APPROVED_SUB_TO_ADMIN, FOS_APPROVED_SUB_TO_FOS, FOS_ONBOARDING_CUSTOMER_NUMBER
from email_server.html_email_format.ds_html import cso_approved_mail_all_admins_html, cso_approved_mail_ds_html, cso_reject_mail_all_admins_html, cso_reject_mail_ds_html, cso_reject_mail_tm_html, fos_admin_reject_mail_ds_html, fos_onboarded_to_admin, fos_onboarded_to_ds, fos_sigh_in_link, gm_approve_mail_ds_HTML, gm_reject_mail_ds_html, gm_reject_mail_tm_html, ops_reject_mail_ds_html, ops_reject_mail_ds_refund_html, ops_reject_mail_tm_html
from email_server.log import log_data
from email_server.utils import send_email


ds_bp = Blueprint('ds', __name__)



# GM Decision: If Rejected: The TM/SH will be notified via email, and the lead will be marked as rejected in the system. Remark will also be provided. 
# Ops Decision: If Rejected: Ops can reject the request, and notifications will be sent to the DS, TM, and SH via email. 


# GM ds reject mail sent to ds
@ds_bp.route('/ds/gm/reject', methods=['POST'])
def gm_reject_mail_ds():
    try:
        data = request.get_json()
        
        # DS mail
        ds_html_body = gm_reject_mail_ds_html(data.get('ds_name'))
        send_email(DS_GM_REJECTED_SUB_DS, data.get('ds_email'), ds_html_body)
        # TM mail
        tm_html_body = gm_reject_mail_tm_html(data.get('tm_name'), data.get('ds_name'))
        send_email(DS_GM_REJECTED_SUB_TM, data.get('tm_email'), tm_html_body)
        
        log_data(message= f"Ds onboarding request is being rejected by GM, received data({data})", 
                     event_type='/gm/ds/reject', log_level=logging.INFO)

        return jsonify({'message': 'Email sent to ds successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/gm/ds/reject', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500


# GM ds approved mail sent to ds
@ds_bp.route('/ds/gm/approved', methods=['POST'])
def gm_approved_mail_tm():
    try:
        data = request.get_json()
       
        ds_html_body = gm_approve_mail_ds_HTML(data.get('ds_name'))
        send_email(DS_GM_APPROVED_SUB_DS, data.get('ds_email'), ds_html_body)

        log_data(message= f"Ds onboarding request is being approved by GM, received data({data})", 
                     event_type='/gm/ds/approved', log_level=logging.INFO)

        return jsonify({'message': 'Email sent to ds successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/gm/ds/approved', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500



# <------------------------------------------------------------------------- ops reject mail's ----------------------------------------------------------------->
# OPS rejected mail sent to ds
@ds_bp.route('/ds/ops/reject', methods=['POST'])
def ops_reject_mail():
    try:

        data = request.get_json()
       
        # DS mail
        ds_html_body = ops_reject_mail_ds_html(data.get('ds_name'))
        send_email(DS_OPS_REJECTED_SUB_DS, data.get('ds_email'), ds_html_body)
        
        # DS Refund mail --  Refund email to DS after OPS rejection
        ds_html_body = ops_reject_mail_ds_refund_html(data.get('ds_name'))
        send_email(DS_OPS_REJECTED_SUB_DS_REFUND, data.get('ds_email'), ds_html_body)
        
        # TM mail
        tm_html_body = ops_reject_mail_tm_html(data.get('tm_name'), data.get('ds_name'))
        send_email(DS_OPS_REJECTED_SUB_TM, data.get('tm_email'), tm_html_body)
        
        log_data(message= f"Ds onboarding request is being rejected by OPS, received data({data})", 
                     event_type='/ops/ds/reject', log_level=logging.INFO)

        return jsonify({'message': 'Email sent to ds successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/ops/ds/reject', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500



#<------------------------------------------------------------------------ Cso  mail's ------------------------------------------------------------------------------------>
# CSO rejected mail sent to ds
@ds_bp.route('/ds/cso/reject', methods=['POST'])
def cso_reject_mail():
    try:
        data = request.get_json()
        ds_name = data.get('ds_name')
        ds_email = data.get('ds_email')
        tm_name = data.get('tm_name')
        tm_email = data.get('tm_email')

        # Mail to DS
        ds_html_body = cso_reject_mail_ds_html(ds_name)
        send_email(DS_CSO_REJECTED_SUB_DS, ds_email, ds_html_body)

        # Mail to Territory Manager (if email exists)
        if tm_email:
            tm_html_body = cso_reject_mail_tm_html(tm_name, ds_name)
            send_email(DS_CSO_REJECTED_SUB_TM, tm_email, tm_html_body)

        # Mail to GM/ OPS/ SH/ RM
        for recipient in data.get('recipients', []) or []:
            admin_html_body = cso_reject_mail_all_admins_html(recipient.get('name'), tm_name, ds_name)
            send_email(DS_CSO_REJECTED_SUB_ADMINS, recipient.get('email'), admin_html_body)

        log_data(
            message=f"CSO rejected DS onboarding request. DS: {ds_name}, Email: {ds_email}, TM: {tm_name}, Recipients: {len(data.get('recipients', []))}",
            event_type='/cso/ds/reject',
            log_level=logging.INFO
        )

        return jsonify({'message': 'Rejection email sent successfully!'}), 200

    except Exception as e:
        log_data(message=f"Error in CSO rejection email: {str(e)}", event_type='/cso/ds/reject', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500

      

@ds_bp.route('/ds/cso/approved', methods=['POST'])
def cso_approved_admin_mail():
    try:
        data = request.get_json()
        ds_name = data.get('ds_name')
        ds_email = data.get('ds_email')
        tm_name = data.get('tm_name')

        # Mail to DS
        ds_html_body = cso_approved_mail_ds_html(ds_name)
        send_email(DS_CSO_APPROVED_SUB_DS, ds_email, ds_html_body)
        
        # Mail to GM/ OPS/ SH/ RM
        for recipient in data.get('recipients', []) or []:
            admin_html_body = cso_approved_mail_all_admins_html(recipient.get('name'), tm_name, ds_name)
            send_email(DS_CSO_APPROVED_SUB_ADMINS, recipient.get('email'), admin_html_body)

        log_data(
            message=f"CSO approved DS onboarding request. DS: {ds_name}, Email: {ds_email}, Recipients: (data.get('recipients', []))",
            event_type='/cso/ds/approved',
            log_level=logging.INFO
        )

        return jsonify({'message': 'Email sent successfully!'}), 200

    except Exception as e:
        log_data(message=f"Error in CSO approval email: {str(e)}", event_type='/cso/ds/approved', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500




# <----------------------------------------------------------------------Fos user --- ops reject mail's ----------------------------------------------------------------->
# Fos request OPS rejected mail sent to ds
@ds_bp.route('/fos/admin/reject', methods=['POST'])
def fos_admin_reject_mail():
    try:

        data = request.get_json()
        required_keys = ['ds_email', 'ds_name', 'fos_name', 'admin_name', 'admin_type']

        if not data or not all(key in data for key in required_keys):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # DS mail
        ds_html_body = fos_admin_reject_mail_ds_html(data.get('ds_name'), data.get('fos_name'), data.get('admin_name'), data.get('admin_type'))
        send_email(FOS_ADMIN_REJECTED_SUB_TO_DS, data.get('ds_email'), ds_html_body)
        
        log_data(message= f"Fos onboarding request is being rejected by {data.get('admin_type')}, received data({data})", 
                     event_type='/fos/admin/reject', log_level=logging.INFO)

        return jsonify({'message': 'Email sent to ds successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/fos/ops/reject', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500



# FOS approved email sent to Fos, DS, RM/SH 
@ds_bp.route('/fos/approved', methods=['POST'])
def fos_onboarded_to():
    try:
        data = request.get_json()
        required_keys = ['fos_name', 'fos_code','fos_email', 'fos_password', 'fos_login_page', 'ds_name','ds_code', 'ds_email', 'admin_recipients']

        if not data or not all(key in data for key in required_keys):
            return jsonify({'error': 'Missing required fields'}), 400

        # Mail to Fos
        fos_html_body = fos_sigh_in_link(data.get('fos_code'), data.get('fos_name'), data.get('fos_password'), data.get('fos_login_page'))
        send_email(FOS_APPROVED_SUB_TO_FOS, data.get('fos_email'), fos_html_body)

        # Mail to DS
        ds_html_body = fos_onboarded_to_ds(data.get('ds_name'), data.get('fos_code'), data.get('fos_name'))
        send_email(FOS_ADMIN_REJECTED_SUB_TO_DS, data.get('ds_email'), ds_html_body)
        
        # Mail to RM/SH
        # Send email to all recipients
        for i in data.get('admin_recipients', []) or []:
            admin_html_body_fos = fos_onboarded_to_admin(i.get('name'), data.get('ds_code'), data.get('fos_code'), data.get('fos_name'))
            send_email(FOS_APPROVED_SUB_TO_ADMIN, i.get('email'), admin_html_body_fos)

        log_data(message= f"Fos onboarding request is being approved by RM, received data({data})", 
                     event_type='/fos/approved', log_level=logging.INFO)

        return jsonify({'message': 'Email sent to admin successfully!'}), 200

    except Exception as e:
        log_data(message=str(e), event_type='/fos/approved', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500
