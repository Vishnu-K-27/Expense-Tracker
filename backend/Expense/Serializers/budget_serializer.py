from rest_framework import serializers
from Expense.Models.budget import Budget


class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Budget
        fields = ["id", "year", "month", "amount"]

    def validate_month(self, value):
        if not (1 <= value <= 12):
            raise serializers.ValidationError("Month must be between 1 and 12.")
        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Budget amount must be positive.")
        return value