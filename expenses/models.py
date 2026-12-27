from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Expense(models.Model):
    CATEGORIES = [(c, c) for c in
                  ["Food", "Travel", "Bills", "Shopping", "Health", "Other"]]

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2,
                                 validators=[MinValueValidator(Decimal("0.01"))])
    category = models.CharField(max_length=20, choices=CATEGORIES)
    date = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return f"{self.title} - {self.amount}"