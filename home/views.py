from django.shortcuts import render,HttpResponse
from datetime import datetime
from home.models import *
from django.contrib import messages

# Create your views here.
def index(request):
    #return HttpResponse("this is home page")
    # context = {
    #     "varible1": "Hamza is great",
    #     "varible2" : "I am learning django"
    # }
    return render(request,"index.html")
def about(request):
    # return HttpResponse("this is about page")
    return render(request,"about.html")
def services(request):
    # return HttpResponse("this is services page")
    return render(request,"services.html")
def contact(request):
    # return HttpResponse("this is contact page")
    if request.method == "POST":
        Name = request.POST.get("name")
        Email = request.POST.get("email")
        Phone = request.POST.get("phone")
        Message = request.POST.get("message")
        contact = Contact(name = Name, email = Email, phone = Phone, message = Message, date = datetime.today())
        contact.save()
        messages.success(request, "Your message is sent")
    return render(request,"contact.html")
