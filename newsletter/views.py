from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect
from django.contrib import messages
from .models import Newsletter

def newsletter(request):
    print("METHOD:", request.method)
    print("POST DATA:", request.POST)
    if request.method == "POST":
        email = request.POST.get("email")

        if email:
            if not Newsletter.objects.filter(email=email).exists():
                Newsletter.objects.create(email=email)
                messages.success(request, "Successfully subscribed!")
            else:
                messages.warning(request, "Email already subscribed.")

    return redirect(request.META.get('HTTP_REFERER', '/'))
