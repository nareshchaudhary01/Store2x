from django.contrib import admin
from .models import Store

@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "organization",
        "code",
        "city",
        "is_active",
    )

    search_fields = (
        "name",
        "code",
    )

    list_filter = (
        "organization",
        "is_active",
    )
# Register your models here.
