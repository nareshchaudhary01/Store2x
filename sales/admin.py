from django.contrib import admin
from .models import Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):

    list_display = (
        "invoice_number",
        "store",
        "status",
        "total",
    )

    list_filter = (
        "status",
        "store",
    )

    search_fields = (
        "invoice_number",
    )

    inlines = [SaleItemInline]


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):

    list_display = (
        "sale",
        "variant",
        "quantity",
        "selling_price",
        "total",
    )
# Register your models here.
