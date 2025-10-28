import logging

from logging.handlers import TimedRotatingFileHandler
import os
from flask import Flask, has_request_context, request

from email_server.db_logging import database_logging

app = Flask(__name__)

# Logging_config
logging.basicConfig(level=logging.INFO)
formatter = logging.Formatter('%(asctime)s --- {%(pathname)s:%(lineno)d} --- %(levelname)s --- %(message)s')
log_file = "email_server_logs/email_server.logs"
log_dir = os.path.dirname(log_file)
 
if not os.path.exists(log_dir):
    os.makedirs(log_dir)
    
file_handler = TimedRotatingFileHandler(log_file, when="D", interval=1, backupCount=90, delay=True, encoding="utf-8")
file_handler.setFormatter(formatter)
app.logger.addHandler(file_handler)


# Logger set
def log_data(message, event_type, log_level, additional_context=None):
    
    if has_request_context():
        browser_info = request.headers.get('User-Agent')
        ip_address = request.headers.get('X-Forwarded-For', request.remote_addr)
        log_message = (f"message: {message}  --- Event: {event_type} --- browser_info: {browser_info} --- "
                       f"ip_address: {ip_address} --- {additional_context or ''}")
    else:
        log_message = (f"message: {message}  --- Event: {event_type} --- {additional_context or ''}")
    
    database_logging(message, event_type, additional_context)
    app.logger.log(log_level, log_message)
