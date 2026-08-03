from django.db import models

from core.models import BaseModel
from organizations.models import Organization

from django.utils.text import slugify
from .services import generate_sku, generate_barcode

class Category(BaseModel):

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="categories"
    )

    name = models.CharField(
        max_length=150
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["name"]
        unique_together = ("organization", "name")

    def __str__(self):
        return self.name

class Brand(BaseModel):

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="brands"
    )

    name = models.CharField(
        max_length=150
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["name"]
        unique_together = ("organization", "name")

    def __str__(self):
        return self.name

class Unit(BaseModel):

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="units"
    )

    name = models.CharField(
        max_length=100
    )

    short_name = models.CharField(
        max_length=20
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["name"]

        constraints = [
            models.UniqueConstraint(
                fields=["organization", "name"],
                name="unique_unit_name_per_organization",
            ),
            models.UniqueConstraint(
                fields=["organization", "short_name"],
                name="unique_unit_short_name_per_organization",
            ),
        ]

    def __str__(self):
        return f"{self.name} ({self.short_name})"

class Tax(BaseModel):

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="taxes"
    )

    name = models.CharField(
        max_length=100
    )

    rate = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["rate"]

        constraints = [
            models.UniqueConstraint(
                fields=["organization", "name"],
                name="unique_tax_name_per_organization",
            )
        ]

    def __str__(self):
        return f"{self.name} ({self.rate}%)"

class Product(BaseModel):

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="products"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products"
    )

    tax = models.ForeignKey(
        Tax,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products"
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(max_length=220)

    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    class Meta:

        ordering = ["name"]

        constraints = [
            models.UniqueConstraint(
                fields=["organization", "slug"],
                name="unique_product_slug_per_org",
            )
        ]

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class ProductVariant(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants"
    )

    unit = models.ForeignKey(
        Unit,
        on_delete=models.PROTECT,
        related_name="variants"
    )

    name = models.CharField(
        max_length=100,
        help_text="Example: 500g, 1kg, XL, 128GB"
    )

    sku = models.CharField(
        max_length=100,
        blank=True
    )

    barcode = models.CharField(
        max_length=100,
        unique=True,
        blank=True
    )

    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    selling_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    mrp = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    track_inventory = models.BooleanField(
        default=True
    )

    low_stock_alert = models.PositiveIntegerField(
        default=10
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = ["product__name", "name"]

        constraints = [
            models.UniqueConstraint(
                fields=["product", "name"],
                name="unique_variant_per_product"
            ),
            models.UniqueConstraint(
                fields=["product", "sku"],
                name="unique_sku_per_product"
            )
        ]
    def save(self, *args, **kwargs):

        if not self.sku:
            self.sku = generate_sku()

        if not self.barcode:
            self.barcode = generate_barcode()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.name} - {self.name}"
# Create your models here.
