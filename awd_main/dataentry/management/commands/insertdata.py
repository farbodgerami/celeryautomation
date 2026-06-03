# iwant to add some data to the database using the custom command

from django.core.management import BaseCommand
from dataentry.models import *

class Command(BaseCommand):
    help = "insert data to the database"

    def handle(self, *args, **kwargs):
        # add 1 data
        # Student.objects.create(name="james",roll_no=123,age=23)
        dataset=[{'roll_no':12,"name":"james","age":390},{'roll_no':182,"name":"jame4s","age":31},{'roll_no':172,"name":"jam5es","age":32},{'roll_no':162,"name":"jam7es","age":33}]
        # listOfStudents=Student.get.all()
        for i in dataset:
            roll_no=i["roll_no"]
            '''returns true if exists'''
            existing_record = Student.objects.filter(roll_no=roll_no).exists()
           
            if not existing_record:
                
                Student.objects.create(name=i["name"],roll_no=i["roll_no"],age=i["age"])
            else:
                self.stdout.write(self.style.WARNING("data already exists"))
              
        self.stdout.write(self.style.SUCCESS("data inserted successfully"))

   
    