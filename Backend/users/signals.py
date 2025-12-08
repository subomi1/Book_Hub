from django.contrib.auth import get_user_model
from django.db.models.signals import post_migrate
from django.dispatch import receiver

User = get_user_model()

@receiver(post_migrate)
def create_super_admin(sender, **kwargs):
    username = "superadmin"
    password = "SuperAdmin123"   # You can change this
    email = "superadmin@example.com"

    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(
            username=username,
            password=password,
            email=email
        )
        print("Super admin created!")
