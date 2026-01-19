from django.http import HttpResponse
from users.models import Product


def add_product(request):
    Product.objects.create(name="Pen", price=10, quantity=100)
    return HttpResponse("Product added")

def view_products(request):
    products = Product.objects.all()

    output = ""
    for p in products:
        output += f"{p.name} - {p.price} - {p.quantity}\n"
    return HttpResponse(output)


def update_product(request):
    p = Product.objects.get(name="Pen")
    p.quantity = 80
    p.save()
    return HttpResponse("Product updated")

# def delete_product(request):
#     p = Product.objects.get(name="Pen")
#     p.delete()
#     return HttpResponse("Product deleted")


# ADD PRODUCT
def add_product(request):
    name = request.GET.get("name")
    price = request.GET.get("price")
    quantity = request.GET.get("quantity")

    Product.objects.create(
        name=name,
        price=price,
        quantity=quantity
    )

    return HttpResponse("Product added successfully")


# VIEW ALL PRODUCTS
def view_products(request):
    products = Product.objects.all()

    if not products:
        return HttpResponse("No products in inventory")

    output = ""
    
    for p in products:
        output += f"{p.name} | Price: {p.price} | Qty: {p.quantity}\n"

    return HttpResponse(output)


# VIEW SINGLE PRODUCT
def view_one_product(request):
    name = request.GET.get("name")

    try:
        p = Product.objects.get(name=name)
        return HttpResponse(f"{p.name} | Price: {p.price} | Qty: {p.quantity}")
    except:
        return HttpResponse("Product not found")


# UPDATE PRODUCT
def update_product(request):
    name = request.GET.get("name")
    quantity = request.GET.get("quantity")

    try:
        p = Product.objects.get(name=name)
        p.quantity = quantity
        p.save()
        return HttpResponse("Product updated successfully")
    except:
        return HttpResponse("Product not found")


# DELETE PRODUCT
def delete_product(request):
    name = request.GET.get("name")

    try:
        p = Product.objects.get(name=name)
        p.delete()
        return HttpResponse("Product deleted successfully")
    except:
        return HttpResponse("Product not found")
