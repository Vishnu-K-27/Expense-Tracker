"""
Expense Controller
------------------
All expense-related endpoints defined as function-based @api_view.

Flow:  Request → Controller → Serializer (validate) → Service (logic/DB) → Response
"""
from django.http import HttpResponse
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from Expense.Serializers.expense_serializer import ExpenseSerializer, ExpenseUpdateSerializer
from Expense.Services.expense_service import (
    get_all_expenses, get_expense_by_id, create_expense,
    update_expense, delete_expense, get_all_categories,
    export_expenses_to_csv,
)

# ── GET /api/expenses/  ───────────────────────────────────────
# ── POST /api/expenses/ ───────────────────────────────────────
@api_view(["GET", "POST"])
def expense_list(request):
    """
    GET  — list all expenses (supports filters via query params)
    POST — create a new expense
    """
    if request.method == "GET":
        filters = {
            "category":  request.query_params.get("category"),
            "month":     request.query_params.get("month"),
            "year":      request.query_params.get("year"),
            "date_from": request.query_params.get("date_from"),
            "date_to":   request.query_params.get("date_to"),
            "min_amount":request.query_params.get("min_amount"),
            "max_amount":request.query_params.get("max_amount"),
            "ordering":  request.query_params.get("ordering", "-date"),
        }
        expenses   = get_all_expenses(filters)
        serializer = ExpenseSerializer(expenses, many=True)
        return Response({
            "success": True,
            "data": {
                "count":   len(serializer.data),
                "results": serializer.data,
            }
        }, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = ExpenseSerializer(data=request.data)
        if serializer.is_valid():
            expense = create_expense(serializer.validated_data)
            return Response({
                "success": True,
                "data": ExpenseSerializer(expense).data,
                "message": "Expense created successfully."
            }, status=status.HTTP_201_CREATED)
        return Response({
            "success": False,
            "data": {},
            "error": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


# ── GET    /api/expenses/<id>/ ────────────────────────────────
# ── PATCH  /api/expenses/<id>/ ────────────────────────────────
# ── DELETE /api/expenses/<id>/ ────────────────────────────────
@api_view(["GET", "PATCH", "DELETE"])
def expense_detail(request, pk):
    """
    GET    — retrieve a single expense
    PATCH  — partially update an expense
    DELETE — delete an expense
    """
    expense = get_expense_by_id(pk)
    if not expense:
        return Response(
            {
                "success": False,
                "data": {},
                "error": f"Expense with ID {pk} not found."
            },
            status=status.HTTP_404_NOT_FOUND,
        )

    if request.method == "GET":
        serializer = ExpenseSerializer(expense)
        return Response({
            "success": True,
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    if request.method == "PATCH":
        serializer = ExpenseUpdateSerializer(expense, data=request.data, partial=True)
        if serializer.is_valid():
            updated = update_expense(expense, serializer.validated_data)
            return Response({
                "success": True,
                "data": ExpenseSerializer(updated).data,
                "message": "Expense updated successfully."
            }, status=status.HTTP_200_OK)
        return Response({
            "success": False,
            "data": {},
            "error": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "DELETE":
        delete_expense(expense)
        return Response(
            {
                "success": True,
                "message": "Expense deleted successfully."
            },
            status=status.HTTP_200_OK,
        )


# ── GET /api/expenses/categories/ ────────────────────────────
@api_view(["GET"])
def category_list(request):
    """Return all valid expense categories."""
    return Response({
        "categories": get_all_categories()
    }, status=status.HTTP_200_OK)


# ── GET /api/expenses/export/csv/ ────────────────────────────
@api_view(["GET"])
def export_csv(request):
    """
    Export expenses to a downloadable CSV file.
    Supports same filters as expense_list.
    """
    filters = {
        "category":  request.query_params.get("category"),
        "month":     request.query_params.get("month"),
        "year":      request.query_params.get("year"),
        "date_from": request.query_params.get("date_from"),
        "date_to":   request.query_params.get("date_to"),
    }
    csv_data = export_expenses_to_csv(filters)
    response = HttpResponse(csv_data, content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="expenses.csv"'
    return response({
        "message": "CSV exported successfully."
    }, status=status.HTTP_200_OK)
    