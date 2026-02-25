from django.http import HttpResponse
from django.shortcuts import render, redirect
from product.models import Product


def index(request):
    products = Product.objects.all()
    featured_products = products[:8]
    new_arrivals = products[8:16]
    context = {
        "featured_products": featured_products,
        "new_arrivals": new_arrivals,
    }
    return render(request, "core/index.html", context)


def about(request):
    return render(request, "core/about.html")


def contact(request):
    return render(request, "core/contact.html")


def cart(request):
    cart = request.session.get("cart", {})
    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)
    cart_items = []
    total = 0
    for product in products:
        quantity = cart.get(str(product.id), 0)
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append(
            {
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )
    context = {"cart_items": cart_items, "cart_total": total}
    return render(request, "core/cart.html", context)


def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    pid = str(product_id)
    if pid in cart:
        cart.pop(pid)
        request.session["cart"] = cart
    return redirect("core:cart")

from django.contrib.auth.forms import UserCreationForm


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")  # built-in login
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})