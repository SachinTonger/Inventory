from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import RegisterForm, ProductForm
from .models import Product

# ✅ User Registration
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("product_list")
    else:
        form = RegisterForm()
    return render(request, "shop/register.html", {"form": form})

# ✅ User Login
from django.contrib.auth.forms import AuthenticationForm
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("product_list")
    else:
        form = AuthenticationForm()
    return render(request, "shop/login.html", {"form": form})

# ✅ User Logout
def logout_view(request):
    logout(request)
    return redirect("login")

# ✅ View Products (All Users)
@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, "shop/product_list.html", {"products": products})

# Helper: check if user is admin
def is_admin(user):
    return user.is_superuser

# ✅ Add Product (Admin Only)
@login_required
@user_passes_test(is_admin)
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "shop/product_form.html", {"form": form})

# ✅ Edit Product (Admin Only)
@login_required
@user_passes_test(is_admin)
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
    return render(request, "shop/product_form.html", {"form": form})

# ✅ Delete Product (Admin Only)
@login_required
@user_passes_test(is_admin)
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "shop/product_confirm_delete.html", {"product": product})
