from awd_main.celery import app
import time 
from django.core.management import call_command
from django.core.mail import EmailMessage
from django.conf import settings
from .utils import *
@app.task
def celery_test_task():
    time.sleep(5)
    mail_subject='test subject'
    message='this is a test email'
    to_email= settings.DEFAULT_TO_EMIAL
    send_email_notification(mail_subject,message,to_email)
    
    return 'Task executed successfully'


@app.task
def import_data_task( file_path, model_name):
    try:
        call_command("importdata", file_path, model_name)
        # we cant pass the request to the celery tasks so below is useless:
        # messages.success(request, "Data Imported Successfully")
    except Exception as e:
        # raise e
        return e
        # messages.error(request, str(e))
    # mail_subject='import data completed'
    # message='tyour data import has beed successfull'
    # to_email= settings.DEFAULT_TO_EMIAL
    # send_email_notification(mail_subject,message,to_email)
    return "Data imported successfully"


@app.task
def export_data_task(model_name):
    try:
        call_command('exportdata',model_name)
    except Exception as e:
            raise e
    file_path=generate_csv_file(model_name)
    mail_subject='export data completed'
    message='your data export has beed successfull'
    to_email= settings.DEFAULT_TO_EMIAL
    send_email_notification(mail_subject,message,to_email,attachments=file_path)
    return "Data exorted successfully"