from django.shortcuts import render,redirect

from .tasks import send_email_task
from .forms import EmailForm
from django.contrib import messages

from .models import Subscriber,Email
def send_email(request):
    if request.method =='POST':
        email_form_from_request= EmailForm(request.POST,request.FILES)
 
        if email_form_from_request.is_valid():
            email_form=email_form_from_request.save()
         
            mail_subject=request.POST.get('subject')
            message=request.POST.get('body')
            
            email_list=request.POST.get('email_list')
      
            email_list=email_form.email_list
           
            subscribers=Subscriber.objects.filter(email_list=email_list)
 
            to_email=[email.email_address for email in subscribers]
            print(to_email) 
            if email_form.attachment:
                attachment = email_form.attachment.path
            else:
                attachment =None
            send_email_task.deley(mail_subject,message,to_email,attachment )
         

            messages.success(request,'email sent successfully')
            return redirect('send_email')
    else:
        email_form= EmailForm()
        context = {'email_form':email_form}
    return render(request,'emails/send-email.html',context)

def track_click(request):
   
    return 

def track_open(request):
    return

def track_dashboard(request):
    emails=Email.objects.all()
    context={'emails':emails}
    return render(request,'emails/track_dashboard.html',context=context)
