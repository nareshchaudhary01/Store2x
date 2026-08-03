from django.db import models
from decimal import Decimal
from core.models import BaseModel


from django.db import models
from decimal import Decimal
from core.models import BaseModel


class Purchase(BaseModel):

    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("POSTED", "Posted"),
        ("CANCELLED", "Cancelled"),
    ]

    PAYMENT_STATUS = [
        ("PENDING", "Pending"),
        ("PARTIAL", "Partial"),
        ("PAID", "Paid"),
    ]

    purchase_number = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    supplier_invoice_number = models.CharField(
        max_length=100,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="DRAFT",
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default="PENDING",
    )

    organization = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.CASCADE,
        related_name="purchases"
    )

    store = models.ForeignKey(
        "stores.Store",
        on_delete=models.CASCADE,
        related_name="purchases"
    )

    warehouse = models.ForeignKey(
        "inventory.Warehouse",
        on_delete=models.PROTECT,
        related_name="purchases"
    )

    supplier = models.ForeignKey(
        "suppliers.Supplier",
        on_delete=models.PROTECT,
        related_name="purchases"
    )

    invoice_number = models.CharField(
        max_length=100,
        blank=True
    )

    invoice_date = models.DateField()

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )

    discount_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )

    tax_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )

    grand_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )

    remarks = models.TextField(
        blank=True
    )

    class Meta:
        ordering = ["-invoice_date"]

    def save(self, *args, **kwargs):

        if not self.purchase_number:

            last_purchase = Purchase.objects.order_by("-id").first()

            if last_purchase and last_purchase.purchase_number.startswith("PUR-"):

                try:
                    last_number = int(last_purchase.purchase_number.split("-")[-1])
                except ValueError:
                    last_number = 0

            else:
                last_number = 0

            self.purchase_number = f"PUR-{last_number + 1:06d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.purchase_number

class PurchaseItem(BaseModel):

    purchase = models.ForeignKey(
        Purchase,
        on_delete=models.CASCADE,
        related_name="items"
    )

    variant = models.ForeignKey(
        "catalog.ProductVariant",
        on_delete=models.PROTECT,
        related_name="purchase_items"
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    purchase_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    discount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )

    tax = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )

    class Meta:
        ordering = ["id"]

    @property
    def subtotal(self):
        return self.quantity * self.purchase_price

    @property
    def total(self):
        return self.subtotal - self.discount + self.tax

    def __str__(self):
        return f"{self.purchase.invoice_number} - {self.variant}"
# Create your models here.
