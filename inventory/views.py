from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TimberProductForm
from .models import TimberProduct

@login_required
def product_list(request):
    query = request.GET.get("q", "").strip()
    products = TimberProduct.objects.all()
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(wood_type__icontains=query)
        )
    total_products = TimberProduct.objects.count()
    total_stock = TimberProduct.objects.aggregate(total=Sum("quantity"))["total"] or 0
    return render(request, "inventory/product_list.html", {
        "products": products,
        "query": query,
        "total_products": total_products,
        "total_stock": total_stock,
    })

@login_required
def product_create(request):
    form = TimberProductForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Timber product added successfully.")
        return redirect("product_list")
    return render(request, "inventory/product_form.html", {"form": form, "heading": "Add timber product"})

@login_required
def product_update(request, pk):
    product = get_object_or_404(TimberProduct, pk=pk)
    form = TimberProductForm(request.POST or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Product details updated.")
        return redirect("product_list")
    return render(request, "inventory/product_form.html", {"form": form, "heading": "Edit timber product"})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(TimberProduct, pk=pk)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted.")
        return redirect("product_list")
    return render(request, "inventory/product_confirm_delete.html", {"product": product})
