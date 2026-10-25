"""
Expense Controller
------------------
All expense-related endpoints defined as function-based @api_view.
Every endpoint requires authentication and only ever touches the
logged-in user's own expenses.

Flow:  Request → Controller → Serializer (validate) → Service (logic/DB) → Response
"""
from django.http import HttpResponse
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from Expense.Serializers.expense_serializer import ExpenseSerializer, ExpenseUpdateSerializer
from Expense.Services.expense_service import (
    get_all_expenses, get_expense_by_id, create_expense,
    update_expense, delete_expense, get_all_categories,
    export_expenses_to_csv,
)


def _not_found(pk):
    return Response(
        {
            "success": False,
            "data": {},
            "error": f"Expense with ID {pk} not found.",
        },
        status=status.HTTP_404_NOT_FOUND,
    )


# ── GET /api/expenses/  ───────────────────────────────────────
# ── POST /api/expenses/ ───────────────────────────────────────
@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def expense_list(request):
    """
    GET  — list the authenticated user's expenses (supports filters via query params)
    POST — create a new expense owned by the authenticated user
    """
    if request.method == "GET":
        filters = {
            "category":  request.query_params.get("category"),
            "month":     request.query_params.get("month"),
            "year":      request.query_params.get("year"),
            "date_from": request.query_params.get("date_from"),
            "date_to":   request.query_params.get("date_to"),
            "min_amount": request.query_params.get("min_amount"),
            "max_amount": request.query_params.get("max_amount"),
            "ordering":  request.query_params.get("ordering", "-date"),
        }
        expenses   = get_all_expenses(request.user, filters)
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
            expense = create_expense(request.user, serializer.validated_data)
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
@permission_classes([IsAuthenticated])
def expense_detail(request, pk):
    """
    GET    — retrieve a single expense (must belong to the authenticated user)
    PATCH  — partially update an expense (must belong to the authenticated user)
    DELETE — delete an expense (must belong to the authenticated user)
    """
    expense = get_expense_by_id(request.user, pk)
    if not expense:
        return _not_found(pk)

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
                "data": {},
                "message": "Expense deleted successfully."
            },
            status=status.HTTP_200_OK,
        )


# ── GET /api/expenses/categories/ ────────────────────────────
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def category_list(request):
    """Return all valid expense categories."""
    return Response({
        "success": True,
        "data": {"categories": get_all_categories()},
    }, status=status.HTTP_200_OK)


# ── GET /api/expenses/export/csv/ ────────────────────────────
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def export_csv(request):
    """
    Export the authenticated user's expenses to a downloadable CSV file.
    Supports the same filters as expense_list.
    """
    filters = {
        "category":  request.query_params.get("category"),
        "month":     request.query_params.get("month"),
        "year":      request.query_params.get("year"),
        "date_from": request.query_params.get("date_from"),
        "date_to":   request.query_params.get("date_to"),
    }
    csv_data = export_expenses_to_csv(request.user, filters)
    response = HttpResponse(csv_data, content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="expenses.csv"'
    return response
