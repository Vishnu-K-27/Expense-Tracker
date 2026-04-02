"""
Expense Service — all business logic lives here.
Controllers call these functions; no DB queries in controllers.
"""
import csv
import io
from Expense.Models.expense import Expense, Category


def get_all_expenses(filters: dict) -> list:
    """Return expenses filtered by category, month, year, date range, amount range."""
    qs = Expense.objects.all()

    if filters.get("category"):
        qs = qs.filter(category=filters["category"])
    if filters.get("month"):
        qs = qs.filter(date__month=filters["month"])
    if filters.get("year"):
        qs = qs.filter(date__year=filters["year"])
    if filters.get("date_from"):
        qs = qs.filter(date__gte=filters["date_from"])
    if filters.get("date_to"):
        qs = qs.filter(date__lte=filters["date_to"])
    if filters.get("min_amount"):
        qs = qs.filter(amount__gte=filters["min_amount"])
    if filters.get("max_amount"):
        qs = qs.filter(amount__lte=filters["max_amount"])

    ordering = filters.get("ordering", "-date")
    qs = qs.order_by(ordering)

    return qs


def get_expense_by_id(expense_id: int) -> Expense | None:
    try:
        return Expense.objects.get(id=expense_id)
    except Expense.DoesNotExist:
        return None


def create_expense(data: dict) -> Expense:
    expense = Expense.objects.create(
        description=data["description"],
        amount=data["amount"],
        category=data.get("category", Category.OTHER),
    )
    return expense


def update_expense(expense: Expense, data: dict) -> Expense:
    for field in ["description", "amount", "category"]:
        if field in data:
            setattr(expense, field, data[field])
    expense.save()
    return expense


def delete_expense(expense: Expense) -> None:
    expense.delete()


def get_all_categories() -> list:
    return [{"value": c.value, "label": c.label} for c in Category]


def export_expenses_to_csv(filters: dict) -> str:
    """Return CSV string of filtered expenses."""
    expenses = get_all_expenses(filters)
    buffer   = io.StringIO()
    writer   = csv.writer(buffer)
    writer.writerow(["ID", "Date", "Description", "Category", "Amount"])
    for e in expenses:
        writer.writerow([e.id, e.date.strftime("%Y-%m-%d"),
                         e.description, e.category, e.amount])
    return buffer.getvalue()