"""
Budget Service — budget CRUD and budget-vs-spending checks.

Every function requires a `user` and only ever touches that user's rows.
"""
from decimal import Decimal
from datetime import date
from django.db.models import Sum
from Expense.Models.budget import Budget
from Expense.Models.expense import Expense


MONTH_NAMES = {
    1: "January", 2: "February", 3: "March",    4: "April",
    5: "May",     6: "June",     7: "July",      8: "August",
    9: "September", 10: "October", 11: "November", 12: "December",
}


def get_all_budgets(user) -> list:
    return Budget.objects.filter(user=user)


def get_budget_by_id(user, budget_id: int) -> Budget | None:
    """Return the budget only if it exists AND belongs to this user."""
    try:
        return Budget.objects.get(id=budget_id, user=user)
    except Budget.DoesNotExist:
        return None


def get_budget_for_month(user, year: int, month: int) -> Budget | None:
    try:
        return Budget.objects.get(user=user, year=year, month=month)
    except Budget.DoesNotExist:
        return None


def create_or_update_budget(user, year: int, month: int, amount: Decimal) -> tuple[Budget, bool]:
    """Returns (budget_instance, created: bool). Scoped to this user."""
    budget, created = Budget.objects.update_or_create(
        user=user, year=year, month=month,
        defaults={"amount": amount},
    )
    return budget, created


def delete_budget(budget: Budget) -> None:
    budget.delete()


def get_summary(user, month: int = None, year: int = None) -> dict:
    """Build the summary payload used by SummarySerializer, scoped to this user."""
    qs = Expense.objects.filter(user=user)

    budget_obj = None
    if month:
        year = year or date.today().year
        qs   = qs.filter(date__month=month, date__year=year)
        budget_obj = get_budget_for_month(user, year, month)

    total = qs.aggregate(total=Sum("amount"))["total"] or Decimal("0.00")
    count = qs.count()

    # Category breakdown
    breakdown_qs = (
        qs.values("category")
          .annotate(total=Sum("amount"))
          .order_by("-total")
    )
    category_breakdown = {row["category"]: row["total"] for row in breakdown_qs}

    budget           = budget_obj.amount if budget_obj else None
    budget_remaining = (budget - total) if budget is not None else None
    budget_exceeded  = (total > budget)  if budget is not None else None

    return {
        "total_expenses":     total,
        "expense_count":      count,
        "month":              month,
        "year":               year,
        "budget":             budget,
        "budget_remaining":   budget_remaining,
        "budget_exceeded":    budget_exceeded,
        "category_breakdown": category_breakdown,
    }
