from django.shortcuts import render,redirect
from django.http import HttpResponse
import time
from dataentry.tasks import *
from .forms import *
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
def home(request):
    return render(request,'home.html')


def celery_test(request):
    celery_test_task.delay()
    return HttpResponse('<h3>Function executed successfully</h3>')


def register(request):
    if request.method == 'POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Registration successfull')
            return redirect('register')
        else:
            context={'form':form}
            return render(request,'register.html',context)
    else:
        form=RegistrationForm()
        context ={'form': form}
        return render(request,'register.html',context)


def login(request):
    if request.method == 'POST':
        form=AuthenticationForm(request,request.POST)
        # print(form)
        username=request.POST.get('username')
        password=request.POST.get('password')
        print(form.is_valid())
        # if form.is_valid():
            # username=form.cleaned_data['username']
            # password=form.cleaned_data['password']
            # print(username)
            # print(password)
        user=auth.authenticate(username=username,password=password)
            # username = request.POST.get('username')
        if user is not None:
            auth.login(request,user)
            return redirect('home')
             
        else:
            messages.error(request,'invalid credential')
 
            return redirect('login')
    else:
        form=AuthenticationForm()
        context ={'form': form}
        return render(request,'login.html',context)

def logout(request):
    auth.logout(request)
    return redirect('home')