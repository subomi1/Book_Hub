from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from django.contrib.auth.models import User

from .serializers import RegisterSerializer, ProfileModelSerializer
from .permissions import IsSuperAdmin, IsAdmin
from .models import ProfileModel

# Create your views here.


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"Message": "User Registered Succesfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    username_or_email = request.data.get('username')
    password = request.data.get('password')

    if not username_or_email or not password:
        return Response({"error": "Username/Email and password are required."}, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(request, username=username_or_email, password=password)
    if user is None:
        try:
            user_obj = User.objects.get(email=username_or_email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            pass

    if user is not None:
        refresh = RefreshToken.for_user(user)

        profile = getattr(user, 'profile', None)
        if profile is None:
            profile = ProfileModel.objects.create(user=user)

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': {
                'username': user.username,
                'email': user.email,
                'is_staff': user.is_staff,
                'fullname': profile.fullname,
                'phone': profile.phone,
                'bio': profile.bio
            },
        }, status=status.HTTP_200_OK)
    else:
        return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)



@api_view(['POST'])
@permission_classes([AllowAny])
def logout_user(request):
    refresh_token = request.data.get('refresh_token')
    if refresh_token is None:
        return Response({"error": "No refresh token"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        token = RefreshToken(refresh_token)
        token.blacklist()
    except TokenError:
        pass

    return Response({"message": "Logout successful"}, status=status.HTTP_205_RESET_CONTENT)


@api_view(['POST'])
@permission_classes([AllowAny])
def refresh_token(request):
    refresh_token = request.data.get('refresh_token')
    if refresh_token is None:
        return Response({"error": "No refresh token provided."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        refresh = RefreshToken(refresh_token)
        new_access_token = str(refresh.access_token)
        return Response({"access": new_access_token}, status=status.HTTP_200_OK)
    except TokenError:
        return Response({"error": "Invalid refresh token."}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_user_profile(request):
    profile = request.user.profile
    serializer = ProfileModelSerializer(
        profile, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Profile updated succesfully",
            "profile": serializer.data
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_password(request):
    user = request.user
    old_password = request.get('old_password')
    new_password = request.get('new_password')
    confirm_password = request.get('confirm_password')

    if not old_password or not new_password or not confirm_password:
        return Response({"error": "All fields must be filled"}, status=status.HTTP_400_BAD_REQUEST)

    if not user.check_password(old_password):
        return Response({"error": "Old password is incorrect."}, status=status.HTTP_400_BAD_REQUEST)

    if new_password != confirm_password:
        return Response({"error": "New passwords do not match."}, status=status.HTTP_400_BAD_REQUEST)
    
    user.set_password(new_password)
    user.save()
    return Response({"message": "Password changed successfully."}, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsSuperAdmin])
def promote_to_admin(request, user_id):
    """
    Super admin can promote a user to 'admin' role.
    They cannot create another super_admin via this endpoint.
    """
    try:
        target_user = User.objects.get(pk=user_id)
    except User.DoesNotExist:
        return Response({"detail": "User not found."}, status=status.HTTP_404_NOT_FOUND)

    if hasattr(target_user, 'profile') and target_user.profile.role == ProfileModel.ROLE_SUPER:
        return Response({"detail": "Cannot modify the Super Admin."}, status=status.HTTP_403_FORBIDDEN)

    target_user.profile.role = ProfileModel.ROLE_ADMIN
    target_user.profile.save()
    return Response({"detail": f"{target_user.username} promoted to admin."}, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsSuperAdmin])
def demote_from_admin(request, user_id):
    """
    Super admin can demote an admin back to a normal user.
    """
    try:
        target_user = User.objects.get(pk=user_id)
    except User.DoesNotExist:
        return Response({"detail": "User not found."}, status=status.HTTP_404_NOT_FOUND)

    if target_user.profile.role == ProfileModel.ROLE_SUPER:
        return Response({"detail": "Cannot modify the Super Admin."}, status=status.HTTP_403_FORBIDDEN)

    target_user.profile.role = ProfileModel.ROLE_USER
    target_user.profile.save()
    return Response({"detail": f"{target_user.username} demoted to user."}, status=status.HTTP_200_OK)
