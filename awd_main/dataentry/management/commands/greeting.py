from django.core.management import BaseCommand

# python manage.py greeting <name>
class Command(BaseCommand):
    help = "Greets the user"#to see this help: python manage.py greeting --help
    def add_arguments(self,parser):
        parser.add_argument("first_name",type=str,help="specifies first_name")
        parser.add_argument("last_name",type=str,help="specifies last_name")
         
    def handle(self, *args, **kwargs):
        # print(kwargs){'verbosity': 1, 'settings': None, 'pythonpath': None, 'traceback': False, 'no_color': False, 'force_color': False, 'skip_checks': False, 'name': 'james'}
        first_name = kwargs['first_name']
        last_name = kwargs['last_name']
        # self.stdout.write(f"Hi {name}, Good Morning")
        self.stdout.write(self.style.SUCCESS(f"Hi {first_name} {last_name}, Good Morning"))
        # to show as error:
        # self.stderr.write(f"Hi {name}, Good Morning")
        # to show as warning:
        # self.stdout.write(self.style.WARNING(f"Hi {last_name}, Good Morning"))
    
    