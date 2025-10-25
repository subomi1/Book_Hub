from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class ProfileModel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    # profile_pix = models.ImageField(null=True,blank=True ,upload_to='profile',default="https://img.favpng.com/17/24/10/computer-icons-user-profile-male-avatar-png-favpng-jhVtWQQbMdbcNCahLZztCF5wk.jpg")
    bio = models.TextField(max_length=500, blank=True)
    phone = models.CharField(max_length=15, blank=True)