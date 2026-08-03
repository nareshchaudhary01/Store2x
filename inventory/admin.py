from django.contrib import admin

from .models import Warehouse, InventoryTransaction, Stock


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "organization",
        "code",
        "is_default",
        "is_active",
    )

    list_filter = (
        "organization",
        "is_active",
    )

    search_fields = (
        "name",
        "code",
    )

@admin.register(InventoryTransaction)
class InventoryTransactionAdmin(admin.ModelAdmin):

    list_display = (
        "variant",
        "warehouse",
        "transaction_type",
        "quantity",
        "created_at",
    )

    list_filter = (
        "transaction_type",
        "warehouse",
    )

    search_fields = (
        "reference",
        "variant__sku",
        "variant__barcode",
    )

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):

    list_display = (
        "variant",
        "warehouse",
        "quantity",
    )

    search_fields = (
        "variant__product__name",
        "variant__sku",
        "variant__barcode",
    )

    list_filter = (
        "warehouse",
    )
# Register your models here.
