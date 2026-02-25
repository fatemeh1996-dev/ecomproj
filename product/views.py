
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Product, ProductRating


def product_list(request):
    products = Product.objects.all()
    return render(request, "core/shop.html", {"products": products})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    user_rating = None
    if request.user.is_authenticated:
        user_rating = ProductRating.objects.filter(product=product, user=request.user).first()

    return render(
        request,
        "core/sproduct.html",
        {"product": product, "user_rating": user_rating},
    )


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get("cart", {})
    pid = str(product.id)
    cart[pid] = cart.get(pid, 0) + 1
    request.session["cart"] = cart
    return redirect("core:cart")


@login_required
def rate_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        try:
            value = int(request.POST.get("rating", 0))
        except (TypeError, ValueError):
            value = 0
        if 1 <= value <= 5:
            rating_obj, _ = ProductRating.objects.update_or_create(
                product=product,
                user=request.user,
                defaults={"value": value},
            )
    return redirect(product.get_absolute_url())
