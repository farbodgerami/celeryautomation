from django.contrib import admin
from .models import *
 
class UploadAdmin(admin.ModelAdmin):
    list_display=['model_name', 'uploaded']
admin.site.register(Upload,UploadAdmin)