import csv
from django.core.management.base import BaseCommand, CommandError
from dataentry.models import *
import datetime
 
from django.apps import apps
from dataentry.utils import *
 
class Command(BaseCommand):
    help="export data from student model to a csv file"
    
    def add_arguments(self,parser):
        parser.add_argument("model_name",type=str,help="name of the model")
        
    def handle (self,*args,**kwargs):
        
        model_name=kwargs['model_name'].capitalize()
        model = None
        
        for app_config in apps.get_app_configs():
            try:
                model=apps.get_model(app_config.label,model_name)
                break 
            except LookupError:
                continue
        
        if not model:
            raise CommandError(f'Model {model_name} not found in any app')
         
            
        data = model.objects.all()
     
        file_path=generate_csv_file(model_name)
        print(file_path)
 
        
        with open(file_path,'w',newline='') as file:
            writer=csv.writer(file)
       
            writer.writerow([field.name for field in model._meta.fields])
 
            for dt in data:
 
                 writer.writerow([getattr(dt,field.name)  for field in model._meta.fields])
                   
        self.stdout.write(self.style.SUCCESS("data exported successfully"))