from django.shortcuts import render,redirect

from .tasks import send_email_task
from .forms import EmailForm
from django.contrib import messages

from .models import Subscriber,Email
def send_email(request):
    if request.method =='POST':
        email_form_from_request= EmailForm(request.POST,request.FILES)
        # print(email_form_from_request)
        if email_form_from_request.is_valid():
            email_form=email_form_from_request.save()
            # print('email_form==>',email_form)#Email object (10)
            # send an email
            mail_subject=request.POST.get('subject')
            message=request.POST.get('body')
            # to_email=request.DEFAULT_TO_EMAIL
            email_list=request.POST.get('email_list')
            # print('email_list==>',email_list)#email_list==> 1 foreign key of developers
            email_list=email_form.email_list
            # print('email_list==>',email_list) #email_list==> Developer
            subscribers=Subscriber.objects.filter(email_list=email_list)
 
            to_email=[email.email_address for email in subscribers]
            print(to_email)#['fb.gerami@gmail.com']
            if email_form.attachment:
                attachment = email_form.attachment.path
            else:
                attachment =None
            send_email_task.deley(mail_subject,message,to_email,attachment )
            # send_email_notification(mail_subject,message,to=to_email,attachment )
            # Display a success message

            messages.success(request,'email sent successfully')
            return redirect('send_email')
    else:
        email_form= EmailForm()
        context = {'email_form':email_form}
    return render(request,'emails/send-email.html',context)

def track_click(request):
    #logic to store tracking info:
    return 

def track_open(request):
    return

def track_dashboard(request):
    emails=Email.objects.all()
    context={'emails':emails}
    return render(request,'emails/track_dashboard.html',context=context)
