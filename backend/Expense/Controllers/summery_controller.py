"""
Summary Controller
------------------
Provides the authenticated user's spending summary with optional budget comparison.

Flow:  Request → Controller → Service (aggregation) → Serializer → Response
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from Expense.Serializers.summery_serializer import SummarySerializer
from Expense.Services.budget_service import get_summary


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def summary(request):
    month_param = request.query_params.get("month")
    year_param  = request.query_params.get("year")

    month = None
    year  = None

    if month_param:
        try:
            month = int(month_param)
            if not (1 <= month <= 12):
                return Response(
                    {
                        "success": False,
                        "data": {},
                        "error": "month must be between 1 and 12."
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
        except ValueError:
            return Response(
                {
                    "success": False,
                    "data": {},
                    "error": "month must be an integer."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

    if year_param:
        try:
            year = int(year_param)
        except ValueError:
            return Response(
                {
                    "success": False,
                    "data": {},
                    "error": "year must be an integer."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

    data       = get_summary(request.user, month=month, year=year)
    serializer = SummarySerializer(data)
    return Response({
        "success": True,
        "data": serializer.data
    }, status=status.HTTP_200_OK)
