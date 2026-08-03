from django.contrib import admin

from .models import Organization, BusinessType


@admin.register(BusinessType)
class BusinessTypeAdmin(admin.ModelAdmin):

    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "business_type",
        "email",
        "phone",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }
# Register your models here.
