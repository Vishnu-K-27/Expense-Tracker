from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)

    USERNAME_FIELD  = "email"       # login with email not username
    REQUIRED_FIELDS = ["username"]

    class Meta:

        app_label = "Expense"
        db_table = "users"

    def __str__(self):
        return self.email