from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Category(models.TextChoices):
    FOOD          = "Food",          "Food"
    TRANSPORT     = "Transport",     "Transport"
    HOUSING       = "Housing",       "Housing"
    ENTERTAINMENT = "Entertainment", "Entertainment"
    HEALTHCARE    = "Healthcare",    "Healthcare"
    SHOPPING      = "Shopping",      "Shopping"
    UTILITIES     = "Utilities",     "Utilities"
    EDUCATION     = "Education",     "Education"
    OTHER         = "Other",         "Other"


class Expense(models.Model):
    description = models.CharField(max_length=255)
    amount      = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    category    = models.CharField(
        max_length=20, choices=Category.choices, default=Category.OTHER
    )
    
    date       = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = "expenses"
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.description} — ${self.amount} ({self.date})"