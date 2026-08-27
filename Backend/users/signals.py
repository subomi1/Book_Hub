import os
from django.contrib.auth import get_user_model
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from dotenv import load_dotenv

load_dotenv()

User = get_user_model()

@receiver(post_migrate)
def create_super_admin(sender, **kwargs):
    username = os.getenv("Super_Admin_Username")
    password = os.getenv("Super_Admin_Password")
    email = os.getenv("Super_Admin_Email")

    if not username or not password or not email:
        return

    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(
            username=username,
            password=password,
            email=email
        )
        print("Super admin created!")