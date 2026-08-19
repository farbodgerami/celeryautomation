from django.shortcuts import render, redirect
from .utils import *
from uploads.models import *
from awd_main import settings
from django.core.management import call_command
from django.contrib import messages
from .models import *
from .tasks import *

  
def import_data(request):
    """
        Handle data import requests.
    
        On POST requests, uploads the selected file, stores the associated model
        name, and queues the data import as a background task using Celery.
        A success message is displayed to the user after the task is queued.
    
        On GET requests, retrieves the available custom models and renders the
        data import page.
    
        Args:
            request: The Django HTTP request object.
    
        Returns:
            HttpResponse: The rendered import data page or a redirect to the
            import data view after a successful POST request.
    """
   
    if request.method == "POST":
        file_path = request.FILES.get("file_path")
        model_name = request.POST.get("model_name")

        upload = Upload.objects.create(file=file_path, model_name=model_name)

        relative_path = str(upload.file.url)
        print(relative_path)
        base_url = str(settings.BASE_DIR)
        file_path = base_url + relative_path
   
        
        import_data_task.delay(file_path,model_name)
        messages.success(request, "Your data is being imported,you will be notified one it is done")
        return redirect("import_data")

    else:
        custom_models = get_all_custom_models()

        context = {"custom_models": custom_models}
    return render(request, "dataentry/importdata.html", context)
 


def export_data(request):
    """
        Handle data export requests.
    
        On POST requests, retrieves the selected model name and queues the data
        export as a background task using Celery. A success message is displayed
        to the user after the task is queued.
    
        On GET requests, retrieves the available custom models and renders the
        data export page.
    
        Args:
            request: The Django HTTP request object.
    
        Returns:
            HttpResponse: The rendered export data page or a redirect to the
            export data view after a successful POST request.
        """
    if request.method =='POST':
        model_name=request.POST.get('model_name')
         
         
        export_data_task.delay(model_name)
        messages.success(request, "Your data is being exported,you will be notified one it is done")
        return redirect('export_data')
    else:
       custom_models = get_all_custom_models()
       context = {"custom_models": custom_models}

    return render(request,'dataentry/exportdata.html',context)












 