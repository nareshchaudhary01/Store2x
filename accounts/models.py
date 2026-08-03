from django.contrib.auth.models import AbstractUser
from django.db import models
from core.models import BaseModel

from .managers import UserManager


class User(AbstractUser, BaseModel):

    username = None

    email = models.EmailField(unique=True)

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email