# from django.db import models
# from django.contrib.auth.models import User

# # Create your models here.


# class ProfileModel(models.Model):
#     ROLE_CHOICES = [
#         ('super_admin', 'Super Admin'),
#         ('admin', 'Admin'),
#         ('user', 'User'),
#     ]
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="user")
#     fullname = models.CharField(max_length=100)
#     # profile_pix = models.ImageField(null=True,blank=True ,upload_to='profile',default="https://img.favpng.com/17/24/10/computer-icons-user-profile-male-avatar-png-favpng-jhVtWQQbMdbcNCahLZztCF5wk.jpg")
#     bio = models.TextField(max_length=500, blank=True)
#     phone = models.CharField(max_length=15, blank=True)



from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


def upload_to(instance, filename):
    return f"images/{instance.user.username}/{filename}"

class ProfileModel(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    fullname = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to=upload_to, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}"



@receiver(post_save, sender=User)
def create_or_update_profile(sender, instance, created, **kwargs):
    if created:
        ProfileModel.objects.create(user=instance)
    else:
        # ensure profile exists
        if not hasattr(instance, 'profile'):
            ProfileModel.objects.create(user=instance)

