from email_server.app import app
from email_server.scheduler import  schedule_daily_email_check

schedule_daily_email_check()

if __name__ == "__main__":
    app.run(debug=True)
