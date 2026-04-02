from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Budget(models.Model):
    year   = models.PositiveIntegerField()
    month  = models.PositiveIntegerField()   # 1–12
    amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )

    class Meta:
        db_table       = "budgets"
        unique_together = ("year", "month")
        ordering        = ["-year", "-month"]

    def __str__(self):
        return f"Budget {self.year}-{self.month:02d}: ${self.amount}"