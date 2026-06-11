from django.core.management import BaseCommand
 
class Command(BaseCommand):
    help = "Greets the user" 
    def add_arguments(self,parser):
        parser.add_argument("first_name",type=str,help="specifies first_name")
        parser.add_argument("last_name",type=str,help="specifies last_name")
         
    def handle(self, *args, **kwargs):
      
        first_name = kwargs['first_name']
        last_name = kwargs['last_name']
       
        self.stdout.write(self.style.SUCCESS(f"Hi {first_name} {last_name}, Good Morning"))
 