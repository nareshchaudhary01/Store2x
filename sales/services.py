from decimal import Decimal

from django.db import transaction

from inventory.models import Stock, InventoryTransaction

from .models import Sale


class SalesService:

    @staticmethod
    @transaction.atomic
    def complete_sale(sale: Sale):

        if sale.status == "COMPLETED":
            return

        grand_total = Decimal("0.00")

        for item in sale.items.select_related("variant"):

            stock = Stock.objects.select_for_update().get(
                organization=sale.organization,
                warehouse=sale.store.warehouse,
                variant=item.variant,
            )

            if stock.quantity < item.quantity:
                raise Exception(
                    f"Insufficient stock for {item.variant}"
                )

            stock.quantity -= item.quantity
            stock.save()

            InventoryTransaction.objects.create(
                organization=sale.organization,
                warehouse=sale.store.warehouse,
                variant=item.variant,
                transaction_type="SALE",
                quantity=item.quantity,
                reference_id=str(sale.id),
            )

            grand_total += item.total

        sale.total = grand_total
        sale.status = "COMPLETED"
        sale.save(update_fields=["total", "status"])