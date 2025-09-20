from rest_framework import serializers
from .models import User

class BaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
    
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        user = super().update(instance, validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user

class CustomerSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        fields = ["first_name", "last_name", "username", "phone", "role"]

class UserAdminSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        fields = ["id", "first_name", "last_name", "username", "phone", "password", "role"]
    
class UserRegisterSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        fields = ["first_name", "last_name", "username", "password", "phone"]