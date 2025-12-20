# from django.contrib.auth.models import User
# from rest_framework import serializers
# from .models import ProfileModel


# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['username', 'email', 'is_staff']


# class ProfileModelSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProfileModel
#         fields = ['fullname', 'phone', 'bio']


# class RegisterSerializer(serializers.ModelSerializer):
#     password1 = serializers.CharField(write_only=True)
#     password2 = serializers.CharField(write_only=True)
#     username = serializers.CharField()
#     email = serializers.EmailField()
#     is_staff = serializers.BooleanField(default=False)
#     fullname = serializers.CharField(required=True)
#     phone = serializers.CharField(required=True)
#     bio = serializers.CharField(required=True)

#     class Meta:
#         model = ProfileModel
#         fields = ['fullname', 'username', 'email', 'password1',
#                   'password2', 'phone', 'bio', 'is_staff']

#     def validate(self, data):
#         if data['password1'] != data['password2']:
#             raise serializers.ValidationError("Passwords do not match.")
#         return data

#     def create(self, validated_data):
#         username = validated_data.pop('username')
#         email = validated_data.pop('email')
#         password = validated_data.pop('password1')
#         is_staff = validated_data.pop('is_staff', False)
#         fullname = validated_data.pop('fullname')
#         phone = validated_data.pop('phone')
#         bio = validated_data.pop('bio')

#         # user = User.objects.create_user(
#         #     username=username, email=email, password=password, is_staff=is_staff)
#         user = User.objects.create_user(
#             username=username,
#             email=email,
#             password=password
#         )
#         user.is_staff = is_staff
#         user.save()
#         profile = ProfileModel.objects.create(
#             user=user,
#             fullname=fullname,
#             phone=phone,
#             bio=bio
#         )

#         # Return serialized user and profile for clean response
#         return {
#             "user": UserSerializer(user).data,
#             "profile": ProfileModelSerializer(profile).data
#         }


# your_app/serializers.py
from django.contrib.auth.models import User
from rest_framework import serializers
from .models import ProfileModel


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class ProfileModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileModel
        fields = ['fullname', 'phone', 'bio', 'avatar']


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password1 = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    fullname = serializers.CharField()
    phone = serializers.CharField(required=False, allow_blank=True)
    bio = serializers.CharField(required=False, allow_blank=True)
    avatar = serializers.ImageField(required=False)

    def validate(self, data):
        if data['password1'] != data['password2']:
            raise serializers.ValidationError("Passwords do not match.")
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError("Username already exists.")
        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email already exists.")
        return data

    def create(self, validated_data):
        avatar = validated_data.pop('avatar', None)
        username = validated_data.pop('username')
        email = validated_data.pop('email')
        password = validated_data.pop('password1')
        fullname = validated_data.pop('fullname', '')
        phone = validated_data.pop('phone', '')
        bio = validated_data.pop('bio', '')

        user = User.objects.create_user(
            username=username, email=email, password=password)

        profile = user.profile  # created by signal
        profile.fullname = fullname
        profile.phone = phone
        profile.bio = bio
        
        if avatar:
            profile.avatar = avatar
        
        profile.save()

        return {
            "user": UserSerializer(user).data,
            "profile": ProfileModelSerializer(profile).data
        }
