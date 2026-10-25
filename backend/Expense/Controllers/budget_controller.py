"""
Budget Controller
-----------------
All budget-related endpoints as function-based @api_view.
Every endpoint requires authentication and only ever touches the
logged-in user's own budgets.

Flow: Request → Controller → Serializer (validate) → Service (logic/DB) → Response
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from Expense.Serializers.budget_serializer import BudgetSerializer
from Expense.Services.budget_service import (
    get_all_budgets, get_budget_by_id,
    create_or_update_budget, delete_budget,
)


def _not_found(pk):
    return Response(
        {
            "success": False,
            "data": {},
            "error": f"Budget with ID {pk} not found.",
        },
        status=status.HTTP_404_NOT_FOUND,
    )


def _duplicate_budget_error():
    return Response(
        {
            "success": False,
            "data": {},
            "error": "A budget for this month and year already exists. Update it instead.",
        },
        status=status.HTTP_400_BAD_REQUEST,
    )


# ── GET  /api/budgets/ ────────────────────────────────────────
# ── POST /api/budgets/ ────────────────────────────────────────
@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def budget_list(request):
    """
    GET  — list the authenticated user's monthly budgets
    POST — create or update a budget for a given (year, month), owned by the authenticated user
    """
    if request.method == "GET":
        budgets    = get_all_budgets(request.user)
        serializer = BudgetSerializer(budgets, many=True)
        return Response(
            {
                "success": True,
                "data": serializer.data,
                "message": "Budgets retrieved successfully."
            }, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = BudgetSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            try:
                budget, created = create_or_update_budget(
                    user=request.user,
                    year=data["year"],
                    month=data["month"],
                    amount=data["amount"],
                )
            except Exception:
                return _duplicate_budget_error()
            return Response(
                {
                    "success": True,
                    "data": BudgetSerializer(budget).data,
                    "message": "Budget created successfully." if created else "Budget updated successfully."
                }, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
        return Response(
            {
                "success": False,
                "data": {},
                "error": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)


# ── GET    /api/budgets/<id>/ ─────────────────────────────────
# ── PATCH  /api/budgets/<id>/ ─────────────────────────────────
# ── DELETE /api/budgets/<id>/ ─────────────────────────────────
@api_view(["GET", "PATCH", "DELETE"])
@permission_classes([IsAuthenticated])
def budget_detail(request, pk):
    """
    GET    — retrieve a single budget (must belong to the authenticated user)
    PATCH  — update the budget amount (must belong to the authenticated user)
    DELETE — remove the budget (must belong to the authenticated user)
    """
    budget = get_budget_by_id(request.user, pk)
    if not budget:
        return _not_found(pk)

    if request.method == "GET":
        serializer = BudgetSerializer(budget)
        return Response(
            {
                "success": True,
                "data": serializer.data,
                "message": "Budget retrieved successfully."
            }, status=status.HTTP_200_OK)

    if request.method == "PATCH":
        serializer = BudgetSerializer(budget, data=request.data, partial=True)
        if serializer.is_valid():
            updated_budget, _ = create_or_update_budget(
                user=request.user,
                year=budget.year,
                month=budget.month,
                amount=serializer.validated_data.get("amount", budget.amount),
            )
            return Response(
                {
                    "success": True,
                    "data": BudgetSerializer(updated_budget).data,
                    "message": "Budget updated successfully."
                }, status=status.HTTP_200_OK)
        return Response(
            {
                "success": False,
                "data": {},
                "error": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    if request.method == "DELETE":
        delete_budget(budget)
        return Response(
            {
                "success": True,
                "data": {},
                "message": "Budget deleted successfully."
            },
            status=status.HTTP_200_OK,
        )
