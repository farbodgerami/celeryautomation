from django.shortcuts import render, redirect
from .utils import *
from uploads.models import *
from awd_main import settings
from django.core.management import call_command
from django.contrib import messages
from .models import *
from .tasks import *

# # without celery
# def import_data(request):
#     # Employee.objects.all().delete()
#     # pass
#     if request.method == "POST":
#         file_path=request.FILES.get('file_path')#file_path is from input form
#         model_name= request.POST.get('model_name')
#         print('file_path->',file_path)
#         print('model_name->', model_name)
#         # save this file to upload model
#         upload=Upload.objects.create(file=file_path,model_name=model_name)
#         # construct the full path
#         relative_path = str(upload.file.url)
#         print(relative_path)#/media/uploads/a_nlDYfI0.csv
#         base_url= str(settings.BASE_DIR)
#         file_path=base_url+relative_path
#         print(file_path)
#         # /home/farbod/Desktop/dev/inprogress/django/djangoautomation/awd_main/media/uploads/student_data_3NnGpwR.csv
#         try:
#             call_command('importdata',file_path,model_name)
#             messages.success(request,'Data Imported Successfully')
#         except Exception as e:
#             messages.error(request,str(e))
#         return redirect('import_data')

#     else:
#         custom_models=get_all_custom_models()
#         # print(all_models)
#         context={
#             'custom_models': custom_models
#         }
#     return render(request,'dataentry/importdata.html',context)

# using celery
def import_data(request):
    # Employee.objects.all().delete()
    # pass
    if request.method == "POST":
        file_path = request.FILES.get("file_path")
        model_name = request.POST.get("model_name")

        upload = Upload.objects.create(file=file_path, model_name=model_name)

        relative_path = str(upload.file.url)
        print(relative_path)
        base_url = str(settings.BASE_DIR)
        file_path = base_url + relative_path
        # check for the csv errors:
        
        import_data_task.delay(file_path,model_name)
        messages.success(request, "Your data is being imported,you will be notified one it is done")
        return redirect("import_data")

    else:
        custom_models = get_all_custom_models()

        context = {"custom_models": custom_models}
    return render(request, "dataentry/importdata.html", context)



# def export_data(request):
#     if request.method =='POST':
#         model_name=request.POST.get('model_name')
#         try:
#             call_command('exportdata',model_name)
#         except Exception as e:
#             raise e
#         messages.success(request,'your data is exported')
 
#         return redirect('export_data')
#     else:
#        custom_models = get_all_custom_models()
#        context = {"custom_models": custom_models}

#     return render(request,'dataentry/exportdata.html',context)




def export_data(request):
    if request.method =='POST':
        model_name=request.POST.get('model_name')
         
         
        export_data_task.delay(model_name)
        messages.success(request, "Your data is being exported,you will be notified one it is done")
        return redirect('export_data')
    else:
       custom_models = get_all_custom_models()
       context = {"custom_models": custom_models}

    return render(request,'dataentry/exportdata.html',context)