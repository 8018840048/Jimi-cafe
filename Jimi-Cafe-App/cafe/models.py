from django.db import models
from django.utils import timezone

class MenuItem(models.Model):
    BREAKFAST = "breakfast"
    TEA = "tea"
    EVENING = "evening"
    SPECIAL = "special"
    CATEGORY_CHOICES = [
        (BREAKFAST, "Morning"),
        (TEA, "Tea Time"),
        (EVENING, "Evening"),
        (SPECIAL, "Sunday Special"),
    ]

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=255, blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=10)
    image = models.ImageField(upload_to="menu/", blank=True, null=True)
    available = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class PaymentSettings(models.Model):
    cafe_name = models.CharField(max_length=100, default="Jimi Cafe")
    phonepe_number = models.CharField(max_length=30, blank=True)
    googlepay_number = models.CharField(max_length=30, blank=True)
    qr_code = models.ImageField(upload_to="payments/", blank=True, null=True)
    delivery_charge = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def __str__(self):
        return self.cafe_name

class Order(models.Model):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PREPARING = "preparing"
    OUT = "out_for_delivery"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (PENDING, "Pending"),
        (CONFIRMED, "Confirmed"),
        (PREPARING, "Preparing"),
        (OUT, "Out for delivery"),
        (DELIVERED, "Delivered"),
        (CANCELLED, "Cancelled"),
    ]

    COD = "cod"
    PHONEPE = "phonepe"
    GOOGLEPAY = "googlepay"
    QR = "qr"
    PAYMENT_CHOICES = [
        (COD, "Cash on delivery"),
        (PHONEPE, "PhonePe"),
        (GOOGLEPAY, "Google Pay"),
        (QR, "QR Code"),
    ]

    order_no = models.CharField(max_length=20, unique=True, editable=False)
    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    address = models.TextField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default=COD)
    payment_reference = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=PENDING)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    delivery_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.order_no:
            stamp = timezone.now().strftime("%m%d%H%M%S")
            self.order_no = f"JIMI{stamp}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.order_no

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    @property
    def line_total(self):
        return self.quantity * self.price
