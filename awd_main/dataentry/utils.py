import datetime
from django.apps import apps
from django.conf import settings
from django.core.mail import EmailMessage
import os
def get_all_custom_models():
    # we need to exclude these models from the desired ones:
    default_models=['ContentType',"Session","LogEntry","Group",'Permission','User','Upload']
    # try to get all the apps
    custom_models=[]
    for model in apps.get_models():
        if model.__name__ not in default_models:
            custom_models.append(model.__name__)
        
        # ['User', 'Student', 'Customer']
    return custom_models
        # print(model)
        # print(model.__name__)
# <class 'django.contrib.admin.models.LogEntry'>
# <class 'django.contrib.auth.models.Permission'>
# <class 'django.contrib.auth.models.Group'>
# <class 'django.contrib.auth.models.User'>
# <class 'django.contrib.contenttypes.models.ContentType'>
# <class 'django.contrib.sessions.models.Session'>
# <class 'dataentry.models.Student'>
# <class 'dataentry.models.Customer'>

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
        # define the csv file name/path
    export_dir='exported_data'
    file_name=f'exported_{model_name}_data_{timestamp}.csv'
    file_path=os.path.join(settings.MEDIA_ROOT,export_dir,file_name)
    print('file_path===>',file_path)
    return  file_path