# iwant to add some data to the database using the custom command

from django.core.management import BaseCommand, CommandError
# from dataentry.models import *
# for importing models from all across the project
from django.apps import apps
import csv
from django.db import DataError
# python manage.py importdata filename
class Command(BaseCommand):
    help = "import data from csv file"
    def add_arguments(self,parser):
        parser.add_argument("file_path",type=str,help="path to the csv file")
        parser.add_argument("model_name",type=str,help="name of the model")
 

   
    def handle(self, *args, **kwargs):
        file_path=kwargs['file_path']
        model_name=kwargs['model_name'].capitalize()
        model = None
        ''' search the model across the installed apps'''
        # print('apps.get_app_configs:',apps.get_app_configs())
        # #apps.get_app_configs: dict_values([<AdminConfig: admin>, <AuthConfig: auth>, <ContentTypesConfig: contenttypes>, <SessionsConfig: sessions>, <MessagesConfig: messages>, <StaticFilesConfig: staticfiles>, <DataentryConfig: dataentry>, <UploadsConfig: uploads>])
        # print(list(apps.get_app_configs()))
        # # [<AdminConfig: admin>, <AuthConfig: auth>, <ContentTypesConfig: contenttypes>, <SessionsConfig: sessions>, <MessagesConfig: messages>, <StaticFilesConfig: staticfiles>, <DataentryConfig: dataentry>, <UploadsConfig: uploads>]
        # print(list(apps.get_app_configs())[6])
        # # <DataentryConfig: dataentry>
        # print(list(apps.get_app_configs())[6].label)
        # # dataentry
        # print('apps.get_model',apps.get_model)
        # #apps.get_model <bound method Apps.get_model of <django.apps.registry.Apps object at 0x7eecaf0d9550>>
        # model=apps.get_model('dataentry',model_name)
        # # model:  <class 'dataentry.models.Customer'>
        # print('model: ',model)
        
        for app_config in apps.get_app_configs():
            try:
                model=apps.get_model(app_config.label,model_name)
                print(model)
                break #stop searching
            except LookupError:
                continue #model not found in this app, so continue searching in other apps
        if not model:
            raise CommandError(f'Model {model_name} not found in any app')
        # to make sure using right model
        # compare csv header with model's field names
        # get the field names of rthe model that we found
        model_fields=[field.name for field in model._meta.fields if field.name != 'id']
        print(model_fields)#['id','customer_name','country']
        with open(file_path,'r') as file:
            reader= csv.DictReader(file)
            # fieldnames vase khode csv.reader hast
            csv_header=reader.fieldnames
            print(csv_header)#['roll_no', 'name', 'age']  
            if csv_header !=model_fields:
                raise DataError(f"csv file doesn't match with themodel name{model_name} table fields ")
            for row in reader: 
                model.objects.create(**row)  
        self.stdout.write(self.style.SUCCESS("data imported successfully"))

# python manage.py importdata /home/farbod/Desktop/dev/inprogress/django/djangoautomation/awd_main/dataentry/management/Datasets/customer_demo_records.csv Customer