from .views import register_user, login_user, update_user_profile, update_password, promote_to_admin, demote_from_admin
from django.urls import path

urlpatterns = [
    path('register/', register_user, name='register'),
    path('login/', login_user, name='login'),
    path('update-profile/', update_user_profile, name='profile-update'),
    path('update-password/', update_password, name='update-password'),
    path('promote-to-admin/', promote_to_admin, name='promote-to-admin'),
    path('demote-from-admin/', demote_from_admin, name='demote-from-admin')
]
