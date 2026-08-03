from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import InventoryTransaction, Stock


@receiver(post_save, sender=InventoryTransaction)
def update_stock(sender, instance, created, **kwargs):

    if not created:
        return

    stock, _ = Stock.objects.get_or_create(
        warehouse=instance.warehouse,
        variant=instance.variant,
        defaults={"quantity": 0},
    )

    if instance.transaction_type in [
        "PURCHASE",
        "SALE_RETURN",
        "OPENING",
    ]:
        stock.quantity += instance.quantity

    elif instance.transaction_type in [
        "SALE",
        "PURCHASE_RETURN",
    ]:
        stock.quantity -= instance.quantity

    stock.save()