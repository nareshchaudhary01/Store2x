from django.contrib import admin, messages

from .models import Purchase, PurchaseItem
from .services import PurchaseService


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 1


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):

    list_display = (
        "invoice_number",
        "supplier",
        "store",
        "invoice_date",
        "status",
    )

    search_fields = (
        "invoice_number",
    )

    list_filter = (
        "status",
        "store",
        "supplier",
    )

    inlines = [PurchaseItemInline]

    print("ADMIN ACTION")

    actions = ["post_purchase"]

    @admin.action(description="Post Selected Purchases")
    def post_purchase(self, request, queryset):

        for purchase in queryset:
            PurchaseService.post_purchase(purchase)

        self.message_user(
            request,
            "Purchase posted successfully.",
            messages.SUCCESS,
        )