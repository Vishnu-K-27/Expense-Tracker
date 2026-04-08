"""
Budget Controller
-----------------
All budget-related endpoints as function-based @api_view.

Flow:Request → Controller → Serializer (validate) → Service (logic/DB) → Response
"""
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response  
from Expense.Serializers.budget_serializer import BudgetSerializer
from Expense.Services.budget_service import (
    get_all_budgets, get_budget_by_id,
    create_or_update_budget, delete_budget,
)

# ── GET  /api/budgets/ ────────────────────────────────────────
# ── POST /api/budgets/ ────────────────────────────────────────
@api_view(["GET", "POST"])
def budget_list(request):
    """
    GET  — list all monthly budgets
    POST — create or update a budget for a given (year, month)
    """
    if request.method == "GET":
        budgets    = get_all_budgets()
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
            budget, created = create_or_update_budget(
                year=data["year"],
                month=data["month"],
                amount=data["amount"],
            )
            return Response(
                {
                    "success": True,
                    "data": BudgetSerializer(budget).data,
                    "message": "Budget created/updated successfully."
                }, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
          
            return Response(
                {
                    "success": True,
                    "data": BudgetSerializer(budget).data,
                    "message": "Budget created/updated successfully."
                }, status=response_status)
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
def budget_detail(request, pk):
    """
    GET    — retrieve a single budget
    PATCH  — update the budget amount
    DELETE — remove the budget
    """
    budget = get_budget_by_id(pk)
    if not budget:
        return Response(
            {

                    "success": False,       
                    "data": {},
                    "error":f"Budget with ID {pk} not found."
                },
            status=status.HTTP_404_NOT_FOUND,
        )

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
            budget, _ = create_or_update_budget(
                year=budget.year,
                month=budget.month,
                amount=serializer.validated_data["amount"],
            )
            return Response(
                {
                    "success": True,
                    "data": BudgetSerializer(budget).data,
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