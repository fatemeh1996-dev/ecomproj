
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        Contact.objects.create(
                       name=name,
                       email=email,
                       subject=subject,
                       message=message
                   )
        # For now just print in terminal
        print(name, email, subject, message)

        messages.success(request, "Your message has been sent successfully!")
        return redirect("contact:contact")

    return render(request, "core/contact.html")
