from django.shortcuts import render, get_object_or_404
from .models import Product, Contact, Orders, OrderUpdate
from math import ceil
import json
import re
from django.db import transaction
from django.db.models import Q
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

# Create your views here.
from django.http import JsonResponse


def index(request):
    allProds = []
    catprods = Product.objects.values('category', 'id')
    cats = {item['category'] for item in catprods}
    for cat in cats:
        prod = Product.objects.filter(category=cat)
        n = len(prod)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))
        allProds.append([prod, range(1, nSlides), nSlides])
    params = {'allProds':allProds}
    return render(request, 'shop/index.html', params)


def about(request):
    return render(request, 'shop/about.html')


def contact(request):
    if request.method=="POST":
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        desc = request.POST.get('desc', '')
        contact = Contact(name=name, email=email, phone=phone, desc=desc)
        contact.save()
    return render(request, 'shop/contact.html')


def tracker(request):
    if request.method == "POST":
        order_id = request.POST.get("orderId", "").strip()
        email = request.POST.get("email", "").strip()
        if not order_id.isdigit() or not email:
            return JsonResponse({"error": "Enter a valid order ID and email."}, status=400)
        order = Orders.objects.filter(order_id=order_id, email__iexact=email).first()
        if not order:
            return JsonResponse({"error": "Order not found."}, status=404)
        updates = list(OrderUpdate.objects.filter(order_id=order.order_id).order_by("timestamp").values("update_desc", "timestamp"))
        return JsonResponse({"order_id": order.order_id, "updates": updates})
    return render(request, 'shop/tracker.html')


def search(request):
    query = request.GET.get("q", "").strip()[:100]
    products = Product.objects.filter(Q(product_name__icontains=query) | Q(category__icontains=query) | Q(desc__icontains=query)) if query else Product.objects.none()
    return render(request, 'shop/search.html', {"products": products[:100], "query": query})


def productView(request, myid):
    return render(request, 'shop/prodview.html', {'product': get_object_or_404(Product, pk=myid)})


def validated_items(raw):
    cart = json.loads(raw)
    if not isinstance(cart, dict) or not 1 <= len(cart) <= 100:
        raise ValueError("Your cart is empty or invalid.")
    clean = {}
    for key, item in cart.items():
        if not re.fullmatch(r"pr[1-9][0-9]{0,9}", key) or not isinstance(item, list) or not item:
            raise ValueError("Invalid cart item.")
        qty = item[0]
        if type(qty) is not int or not 1 <= qty <= 100:
            raise ValueError("Invalid quantity.")
        product = Product.objects.filter(pk=int(key[2:])).first()
        if not product or product.price < 0:
            raise ValueError("A product is no longer available.")
        clean[key] = [qty, product.product_name, product.price]
    result = json.dumps(clean)
    if len(result) > 5000:
        raise ValueError("Cart is too large.")
    return result


def checkout(request):
    if request.method=="POST":
        items_json = request.POST.get('itemsJson', '')
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address1', '') + " " + request.POST.get('address2', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        phone = request.POST.get('phone', '')
        try:
            items_json = validated_items(items_json)
            validate_email(email)
            fields = [(name,90),(email,111),(address.strip(),111),(city,111),(state,111),(zip_code,111),(phone,111)]
            if any(not value.strip() or len(value)>limit for value,limit in fields):
                raise ValueError("Enter valid shipping information.")
        except (ValueError, TypeError, ValidationError):
            return render(request, 'shop/checkout.html', {'checkout_error': "Check your cart and shipping details."}, status=400)
        order = Orders(items_json=items_json, name=name, email=email, address=address, city=city,
                       state=state, zip_code=zip_code, phone=phone)
        with transaction.atomic():
            order.save()
            OrderUpdate.objects.create(order_id=order.order_id, update_desc="The order has been placed")
        thank = True
        id = order.order_id
        return render(request, 'shop/checkout.html', {'thank':thank, 'id': id})
    return render(request, 'shop/checkout.html')
