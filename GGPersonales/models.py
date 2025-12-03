from django.db import models
from django.contrib.auth.models import User


class ExpenseCategory(models.Model):
    name = models.CharField(max_length=100)
    percent = models.FloatField(help_text="Porcentaje para esta categoría")

    def __str__(self):
        return f"{self.name} ({self.percent}%)"


class PersonalExpense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Gasto de {self.user.username} - {self.amount}"


class ExpenseLine(models.Model):
    expense = models.ForeignKey(
        PersonalExpense,
        on_delete=models.CASCADE,
        related_name="lines"
    )
    category = models.ForeignKey(ExpenseCategory, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def calculate_amount(self):
        """Calcula el monto basado en el porcentaje."""
        self.amount = self.expense.amount * (self.category.percent / 100)

    def save(self, *args, **kwargs):
        self.calculate_amount()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.category.name}: {self.amount}"
