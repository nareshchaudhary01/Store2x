from django.db import models
from core.models import BaseModel


class BusinessType(BaseModel):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Organization(BaseModel):

    business_type = models.ForeignKey(
        BusinessType,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(unique=True)

    email = models.EmailField(blank=True)

    phone = models.CharField(max_length=20, blank=True)

    address = models.TextField(blank=True)

    city = models.CharField(max_length=100, blank=True)

    state = models.CharField(max_length=100, blank=True)

    country = models.CharField(
        max_length=100,
        default="India"
    )

    pincode = models.CharField(
        max_length=10,
        blank=True
    )

    logo = models.ImageField(
        upload_to="organization/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name
# Create your models here.
