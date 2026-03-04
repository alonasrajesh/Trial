from rest_framework import serializers
from Mobile.models import *
from Laptop.models import *
from SmartWatch.models import *
from django.contrib.auth.models import User

# MOBILE
class MobileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mobile
        fields = '__all__'

#LAPTOP
class LaptopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laptop
        fields = '__all__' 

#WATCH
class WatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Watch
        fields = '__all__' 

#REGISTER
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username','email','password']


    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email']
        )
        return user
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username','password']
