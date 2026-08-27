from django.contrib import admin
from .models import MenuItem, PaymentSettings, Order, OrderItem

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "available", "sort_order")
    list_filter = ("category", "available")
    search_fields = ("name",)

@admin.register(PaymentSettings)
class PaymentSettingsAdmin(admin.ModelAdmin):
    list_display = ("cafe_name", "phonepe_number", "googlepay_number", "delivery_charge")

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("price",)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_no", "customer_name", "phone", "total", "payment_method", "status", "created_at")
    list_filter = ("status", "payment_method")
    search_fields = ("order_no", "customer_name", "phone")
    list_editable = ("status",)
    inlines = [OrderItemInline]
