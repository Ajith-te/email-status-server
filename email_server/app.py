import logging
from flask import Flask, request, jsonify
from flask_cors import CORS

from config import EMAIL_SERVER_USER_ID
from email_server.csp_status import csp_bp
from email_server.log import log_data
from email_server.product import pro_bp
from email_server.ds import ds_bp
from email_server.deboarding import deboard_bp
from email_server.utils import send_email
from email_server.html_email_format.product_format import common_email_html


app = Flask(__name__)
CORS(app)

app.register_blueprint(csp_bp)
app.register_blueprint(pro_bp)
app.register_blueprint(ds_bp)
app.register_blueprint(deboard_bp)

# Index pages
@app.route('/')
def index():
    log_data(message="home", event_type='/', log_level=logging.INFO)
    return 'CSP status email server V.00'


@app.route('/email_server', methods=['POST'])
def email_server():
    try:
        data = request.get_json()
        headers = request.headers
        log_data(message = "starting the email server", event_type='/email_server', log_level=logging.INFO, 
                 additional_context={'request_json_data': data, 'Authorization': headers.get('Authorization')})

        if not headers.get('Authorization') or headers.get('Authorization') != EMAIL_SERVER_USER_ID:
            log_data(message = "Unauthorized access", event_type='/email_server', log_level=logging.ERROR)
            return jsonify({'error': 'Unauthorized access'}), 401
        
        required_fields = ['email_subject', 'recipients', 'content']
        missing_fields = [field for field in required_fields if not data.get(field)]
        if missing_fields:
            return jsonify({'error': f"Missing mandatory field: {', '.join(missing_fields)}"}), 400
        for recipient in data['recipients']:
            html_body = common_email_html(recipient['name'], data['content'])
            send_email(data['email_subject'], recipient['email'], html_body)
        
        log_data(message = f"Email sent successfully!", event_type='/email_server', log_level=logging.INFO, additional_context={'request_data': data})
        return jsonify({'message': 'Email sent successfully!'}), 200

    except Exception as e:
        log_data(message = str(e), event_type='/email_server', log_level=logging.ERROR)
        return jsonify({'error': str(e)}), 500
