from django.shortcuts import render
from Mobile.models import *
from Laptop.models import *
from SmartWatch.models import *
from .serializers import *
from rest_framework import generics
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
# Create your views here.

# MOBILE
class MobileView(generics.ListCreateAPIView):
    queryset = Mobile.objects.all()
    serializer_class = MobileSerializer

class MobileViewDetails(generics.RetrieveDestroyAPIView):
    queryset = Mobile.objects.all()
    serializer_class = MobileSerializer

# LAPTOP
class LaptopView(generics.ListCreateAPIView):
    queryset = Laptop.objects.all()
    serializer_class = LaptopSerializer

class LaptopViewDetails(generics.RetrieveDestroyAPIView):
    queryset = Laptop.objects.all()
    serializer_class = LaptopSerializer

# WATCH
class WatchView(generics.ListCreateAPIView):
    queryset = Watch.objects.all()
    serializer_class = WatchSerializer

class WatchViewDetails(generics.RetrieveDestroyAPIView):
    queryset = Watch.objects.all()
    serializer_class = WatchSerializer

#REGISTER
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class UserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
