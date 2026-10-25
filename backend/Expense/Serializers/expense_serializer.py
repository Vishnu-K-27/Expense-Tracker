from rest_framework import serializers
from Expense.Models.expense import Expense, Category


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Expense
        fields = ["id", "description", "amount", "category",
                  "date", "created_at", "updated_at"]
        read_only_fields = ["id", "date", "created_at", "updated_at"]

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be a positive number.")
        return value

    def validate_category(self, value):
        valid = [c.value for c in Category]
        if value not in valid:
            raise serializers.ValidationError(
                f"Invalid category. Choose from: {', '.join(valid)}"
            )
        return value


class ExpenseUpdateSerializer(serializers.ModelSerializer):
    """Used for PATCH — all fields optional."""
    class Meta:
        model  = Expense
        fields = ["description", "amount", "category"]
        extra_kwargs = {
            "description": {"required": False},
            "amount":      {"required": False},
            "category":    {"required": False},
        }

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be a positive number.")
        return value