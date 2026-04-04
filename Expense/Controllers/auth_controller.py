"""
Auth Controller
───────────────
Handles all authentication endpoints.
register, login, logout, me, change-password
"""
import logging
from rest_framework import status
from rest_framework.decorators  import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from Expense.Serializers.auth_serializer import (
    RegisterSerializer,
    UserSerializer,
    ChangePasswordSerializer,
)
from Expense.Services.auth_service import (
    register_user,
    change_password,
)

logger = logging.getLogger("auth.controller")


# ── POST /api/auth/register/ ──────────────────────────────────
@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    """
    Register new user.
    AllowAny = no token needed for this endpoint.
    """
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        try:
            user    = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                "message": "Account created successfully.",
                "user": UserSerializer(user).data,
                "tokens": {
                    "access":  str(refresh.access_token),
                    "refresh": str(refresh),
                },
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            print(e)
            return Response(
                {"error": "Registration failed. Please try again."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ── POST /api/auth/logout/ ────────────────────────────────────
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout(request):
    """
    Logout — blacklists refresh token so it
    cannot be used again.
    """
    try:
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response(
                {"error": "Refresh token is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response(
            {"message": "Logged out successfully."},
            status=status.HTTP_200_OK,
        )
    except TokenError:
        return Response(
            {"error": "Invalid or expired token."},
            status=status.HTTP_400_BAD_REQUEST,
        )


# ── GET /api/auth/me/ ─────────────────────────────────────────
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    """
    Return current logged in user info.
    request.user is automatically set by JWT.
    """
    serializer = UserSerializer(request.user)
    return Response(serializer.data, status=status.HTTP_200_OK)


# ── POST /api/auth/change-password/ ──────────────────────────
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def change_password_view(request):
    """
    Change password for logged in user.
    Requires old password to confirm identity.
    """
    serializer = ChangePasswordSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        try:
            success, error = change_password(
                user         = request.user,
                old_password = data["old_password"],
                new_password = data["new_password"],
            )
            if not success:
                return Response(
                    {"error": error},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            return Response(
                {"message": "Password changed successfully."},
                status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                {"error": "Failed to change password."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)