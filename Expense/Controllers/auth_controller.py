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
    LoginSerializer,
    RegisterSerializer,
    UserSerializer,
    ChangePasswordSerializer,
)
from Expense.Services.auth_service import (
    register_user,
    login_user,
    change_password,
    get_user_by_id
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
            user    = register_user(serializer.validated_data)
            
            return Response({
                "success": True,
                "data":user,
                "message": "Account created successfully.",
               
              
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            print(e)
            return Response(
                {
                    "success": False,
                    "data": {},
                    "error": "Registration failed. Please try again."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    return Response({
        "success": False,
        "data": {},
        "error": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)

# ── POST /api/auth/login/ ─────────────────────────────────────
@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    """
    Login with email and password.
    Returns access + refresh tokens.
    """
    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    email    = serializer.validated_data["email"]
    password = serializer.validated_data["password"]

    # Call service for business logic
    user, error = login_user(email=email, password=password)

    if error:
        return Response({
            "success": False,
            "data": {},
            "error": error},
             status=status.HTTP_401_UNAUTHORIZED)

    # Generate tokens
    refresh = RefreshToken.for_user(user)
    return Response({
        "message": "Login successful.",
        "user":    UserSerializer(user).data,
        "tokens": {
            "access":  str(refresh.access_token),
            "refresh": str(refresh),
        },
    }, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([AllowAny])
def refresh(request):
    """
    Refresh access token using refresh token.
    """
    refresh_token = request.data.get("refresh")
    if not refresh_token:
        return Response(
            {
                "success": False,
                "data": {},
                "error": "Refresh token is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )
    try:
        token = RefreshToken(refresh_token)
        new_access_token = str(token.access_token)
        return Response({
            "success": True,
            "data": {
                "access": new_access_token
            },
            "message": "Token refreshed successfully."
        }, status=status.HTTP_200_OK)
    except TokenError:
        return Response(
            {
                "success": False,
                "data": {},
                "error": "Invalid or expired refresh token."},
            status=status.HTTP_400_BAD_REQUEST,
        )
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

                {
                    "success": False,
                    "data": {},
                    "error": "Refresh token is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response(

            {
                "success": True,
                "data": {},

                "message": "Logged out successfully."},
            status=status.HTTP_200_OK,
        )
    except TokenError:
        return Response(
            {
                "success": False,
                "data": {},
                "error": "Invalid or expired token."},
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
    user = get_user_by_id(request.user.id)
    if user:
        serializer = UserSerializer(user)
        return Response(
            {
                "success": True,
                "data": serializer.data,
                "message": "User info retrieved successfully."
            },
            status=status.HTTP_200_OK
        )
    else:
        return Response(
            {
                "success": False,
                "data": {},
                "message": "User not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )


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
                return Response({
                    
                    "success": False,
                    "data": {},
                    "message": "Old PassWord is Wrong.",
                },
                status=status.HTTP_400_BAD_REQUEST,)
            return Response(
            { 
               "success": True,
               "data": {},
            "message": "Password changed successfully."},
            status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                
                {
                    "success": False,
                    "data": {},
                    "error": "Failed to change password."
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)