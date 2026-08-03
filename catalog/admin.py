from django.contrib import admin

from .models import (
    Category,
    Brand,
    Unit,
    Tax,
    Product,
    ProductVariant,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "organization",
        "is_active",
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "organization",
        "is_active",
    )


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "organization",
        "is_active",
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "organization",
        "is_active",
    )

@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "short_name",
        "organization",
        "is_active",
    )

    search_fields = (
        "name",
        "short_name",
    )

    list_filter = (
        "organization",
        "is_active",
    )

@admin.register(Tax)
class TaxAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "rate",
        "organization",
        "is_active",
    )

    list_filter = (
        "organization",
        "is_active",
    )

    search_fields = (
        "name",
    )

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "organization",
        "category",
        "brand",
        "is_active",
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "organization",
        "category",
        "brand",
        "is_active",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):

    list_display = (
        "product",
        "name",
        "sku",
        "barcode",
        "selling_price",
        "is_active",
    )

    search_fields = (
        "product__name",
        "sku",
        "barcode",
    )

    list_filter = (
        "is_active",
        "track_inventory",
    )
# Register your models here.
