from rest_framework import serializers


class SummarySerializer(serializers.Serializer):
    total_expenses     = serializers.DecimalField(max_digits=12, decimal_places=2)
    expense_count      = serializers.IntegerField()
    month              = serializers.IntegerField(allow_null=True)
    year               = serializers.IntegerField(allow_null=True)
    budget             = serializers.DecimalField(max_digits=12, decimal_places=2, allow_null=True)
    budget_remaining   = serializers.DecimalField(max_digits=12, decimal_places=2, allow_null=True)
    budget_exceeded    = serializers.BooleanField(allow_null=True)
    category_breakdown = serializers.DictField(child=serializers.DecimalField(max_digits=12, decimal_places=2))