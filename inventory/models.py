from django.db import models

from core.models import BaseModel


class Warehouse(BaseModel):

    organization = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.CASCADE,
        related_name="warehouses"
    )

    name = models.CharField(
        max_length=150
    )

    code = models.CharField(
        max_length=20
    )

    address = models.TextField(
        blank=True
    )

    is_default = models.BooleanField(
        default=False
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = ["name"]

        constraints = [
            models.UniqueConstraint(
                fields=["organization", "code"],
                name="unique_warehouse_code"
            )
        ]

    def __str__(self):
        return self.name


class InventoryTransaction(BaseModel):

    TRANSACTION_TYPES = [
        ("PURCHASE", "Purchase"),
        ("SALE", "Sale"),
        ("SALE_RETURN", "Sale Return"),
        ("PURCHASE_RETURN", "Purchase Return"),
        ("ADJUSTMENT", "Adjustment"),
        ("TRANSFER", "Transfer"),
        ("OPENING", "Opening Stock"),
    ]

    warehouse = models.ForeignKey(
        "inventory.Warehouse",
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    variant = models.ForeignKey(
        "catalog.ProductVariant",
        on_delete=models.CASCADE,
        related_name="inventory_transactions"
    )

    transaction_type = models.CharField(
        max_length=30,
        choices=TRANSACTION_TYPES
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    reference = models.CharField(
        max_length=100,
        blank=True
    )

    note = models.TextField(
        blank=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.variant} ({self.transaction_type})"

class Stock(BaseModel):

    warehouse = models.ForeignKey(
        "inventory.Warehouse",
        on_delete=models.CASCADE,
        related_name="stocks"
    )

    variant = models.ForeignKey(
        "catalog.ProductVariant",
        on_delete=models.CASCADE,
        related_name="stocks"
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    class Meta:

        ordering = ["variant__product__name"]

        constraints = [
            models.UniqueConstraint(
                fields=["warehouse", "variant"],
                name="unique_stock_per_warehouse_variant"
            )
        ]

    def __str__(self):
        return f"{self.variant} - {self.warehouse}"
# Create your models here.
