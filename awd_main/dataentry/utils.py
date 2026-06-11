import datetime
from django.apps import apps
from django.conf import settings
from django.core.mail import EmailMessage
import os
def get_all_custom_models():
 
    default_models=['ContentType',"Session","LogEntry","Group",'Permission','User','Upload']
    
    custom_models=[]
    for model in apps.get_models():
        if model.__name__ not in default_models:
            custom_models.append(model.__name__)
         
    return custom_models
 

def send_email_notification(mail_subject,message,to_email,attachments=None):
    try:
        pass
        from_email= settings.DEFAULT_FROM_EMAIL
        
        mail=EmailMessage(mail_subject,message, from_email,to=[to_email] ) 
        if attachments is not None:
            mail.attach_file(attachments)
        mail.send()
    except Exception as e:
        raise e
    
def generate_csv_file(model_name):
    timestamp=datetime.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
      
    export_dir='exported_data'
    file_name=f'exported_{model_name}_data_{timestamp}.csv'
    file_path=os.path.join(settings.MEDIA_ROOT,export_dir,file_name)
    print('file_path===>',file_path)
    return  file_path