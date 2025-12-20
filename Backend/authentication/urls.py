from .views import register_user, login_user, update_user_profile, update_password
from django.urls import path

urlpatterns = [
    path('register/', register_user, name='register'),
    path('login/', login_user, name='login'),
    path('update-profile/', update_user_profile, name='profile-update'),
    path('update-password/', update_password, name='update-password')
]
