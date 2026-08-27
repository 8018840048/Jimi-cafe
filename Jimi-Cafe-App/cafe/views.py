from decimal import Decimal
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import MenuItem, PaymentSettings, Order, OrderItem

def payment_settings():
    return PaymentSettings.objects.first() or PaymentSettings.objects.create()

def home(request):
    items = MenuItem.objects.filter(available=True).order_by("category", "sort_order", "name")
    return render(request, "cafe/home.html", {"items": items, "pay": payment_settings(), "now": timezone.localtime()})

def order(request):
    if request.method == "POST":
        item_ids = request.POST.getlist("item_id")
        quantities = request.POST.getlist("qty")
        selected = []
        subtotal = Decimal("0")
        for raw_id, raw_qty in zip(item_ids, quantities):
            try:
                item = MenuItem.objects.get(pk=int(raw_id), available=True)
                qty = max(1, int(raw_qty))
            except (ValueError, MenuItem.DoesNotExist):
                continue
            selected.append((item, qty))
            subtotal += item.price * qty

        if not selected:
            messages.error(request, "Please select at least one item.")
            return redirect("home")

        pay = payment_settings()
        delivery = pay.delivery_charge
        total = subtotal + delivery

        customer_name = request.POST.get("customer_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        address = request.POST.get("address", "").strip()
        payment_method = request.POST.get("payment_method", "cod")
        payment_reference = request.POST.get("payment_reference", "").strip()
        notes = request.POST.get("notes", "").strip()

        if not customer_name or not phone or not address:
            messages.error(request, "Name, phone and delivery address are required.")
            return render(request, "cafe/checkout.html", {"selected": selected, "subtotal": subtotal, "delivery": delivery, "total": total, "pay": pay})

        order_obj = Order.objects.create(
            customer_name=customer_name, phone=phone, address=address,
            payment_method=payment_method, payment_reference=payment_reference,
            subtotal=subtotal, delivery_charge=delivery, total=total, notes=notes
        )
        for item, qty in selected:
            OrderItem.objects.create(order=order_obj, menu_item=item, quantity=qty, price=item.price)
        return redirect("order_detail", order_no=order_obj.order_no)

    return redirect("home")

def track_order(request):
    order_obj = None
    if request.method == "POST":
        number = request.POST.get("order_no", "").strip()
        order_obj = Order.objects.filter(order_no__iexact=number).first()
        if not order_obj:
            messages.error(request, "Order number not found.")
    return render(request, "cafe/track.html", {"order": order_obj})

def order_detail(request, order_no):
    obj = get_object_or_404(Order, order_no=order_no)
    return render(request, "cafe/order_detail.html", {"order": obj, "pay": payment_settings()})
