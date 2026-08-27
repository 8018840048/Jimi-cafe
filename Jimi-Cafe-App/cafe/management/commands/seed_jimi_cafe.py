from django.core.management.base import BaseCommand
from cafe.models import MenuItem, PaymentSettings

class Command(BaseCommand):
    help = "Create/update Jimi Cafe starter menu and payment settings."

    def handle(self, *args, **options):
        items = [
            ("Idli", "breakfast"),
            ("Vada", "breakfast"),
            ("Samosa", "tea"),
            ("Vada", "tea"),
            ("Jalebi", "tea"),
        ]
        for name, category in items:
            obj, created = MenuItem.objects.get_or_create(
                name=name, category=category,
                defaults={"price": 10, "available": True}
            )
            if category in ("breakfast", "tea"):
                obj.price = 10
                obj.available = True
                obj.save()

        pay = PaymentSettings.objects.first() or PaymentSettings.objects.create()
        pay.phonepe_number = "8018840048"
        pay.save()

        self.stdout.write(self.style.SUCCESS(
            "Jimi Cafe starter menu and PhonePe number configured. "
            "Evening prices remain to be added."
        ))
