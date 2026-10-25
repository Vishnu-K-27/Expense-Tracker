from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal


class Budget(models.Model):
    user   = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="budgets",
    )
    year   = models.PositiveIntegerField()
    month  = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(12)]
    )
    amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )

    class Meta:
        db_table       = "budgets"
        unique_together = ("user", "year", "month")
        ordering        = ["-year", "-month"]

    def __str__(self):
        return f"Budget {self.user_id} {self.year}-{self.month:02d}: ${self.amount}"
