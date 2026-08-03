from django.db import transaction

from inventory.models import InventoryTransaction


class PurchaseService:

    @staticmethod
    @transaction.atomic
    def post_purchase(purchase):

        print("POST PURCHASE CALLED:", purchase.id)

        if purchase.status == "POSTED":
            print("Already POSTED")
            return

        for item in purchase.items.select_related("variant"):

            InventoryTransaction.objects.create(
                warehouse=purchase.warehouse,
                variant=item.variant,
                transaction_type="PURCHASE",
                quantity=item.quantity,
                reference=str(purchase.id),
            )

        purchase.status = "POSTED"
        purchase.save(update_fields=["status"])