import csv
from django.core.management.base import BaseCommand, CommandError
from dataentry.models import *
import datetime
# python manage.py exportdata
from django.apps import apps
from dataentry.utils import *
# command:  python manage.py exportdata  student
class Command(BaseCommand):
    help="export data from student model to a csv file"
    
    def add_arguments(self,parser):
        parser.add_argument("model_name",type=str,help="name of the model")
        
    def handle (self,*args,**kwargs):
        
        model_name=kwargs['model_name'].capitalize()
        model = None
        # search the model across the installed apps
        for app_config in apps.get_app_configs():
            try:
                model=apps.get_model(app_config.label,model_name)
                break #stop searching
            except LookupError:
                continue
        
        if not model:
            raise CommandError(f'Model {model_name} not found in any app')
            # self.stderr.write(f'Model {model_name} not found in any app')
            # return 
            
        data = model.objects.all()
        #generates csv file path
        file_path=generate_csv_file(model_name)
        print(file_path)
 
        
        with open(file_path,'w',newline='') as file:
            writer=csv.writer(file)
            # write the CSV header
            writer.writerow([field.name for field in model._meta.fields])
            # print(model._meta)#dataentry.customer
            # print(model._meta.fields)#(<django.db.models.fields.BigAutoField: id>, <django.db.models.fields.CharField: customer_name>, <django.db.models.fields.CharField: country>)
            # for field in model._meta.fields:
            #     print(field)
            #     print(field.name)
                    # dataentry.Student.id
                    # id
                    # dataentry.Student.roll_no
                    # roll_no
                    # dataentry.Student.name
                    # name
                    # dataentry.Student.age
                    # age
            # write data rows:
            for dt in data:
                # print('dtddddddddddddddd',dt.id)#Andrei Ivanov
                # for field in model._meta.fields:
                #   print(getattr(dt,field.name))
                # agha in in kar ro mikone ke mige objecte dt, atribute folan. masalan age
                #   print(getattr(dt,'age'))
                    # it getattr(the ultimate technic!!!!!!!!!!!!!!!!!!!)
                    #  mige be ezaye har dt boro dar model._meta.fields(field haye model) peymayesh kon va
                    # ba getattr esme field ro begir va dar dt value motenazer ro benevis
                 writer.writerow([getattr(dt,field.name)  for field in model._meta.fields])
                    # pass
        
        self.stdout.write(self.style.SUCCESS("data exported successfully"))