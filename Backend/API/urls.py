from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('mobile/',MobileView.as_view(),name='mobile'),
    path('mobile/<int:pk>',MobileViewDetails.as_view(),name='mobileDetails'),
    path('laptop/',LaptopView.as_view(),name='laptop'),
    path('laptop/<int:pk>',LaptopViewDetails.as_view(),name='lapotpDetails'),
    path('watch/',WatchView.as_view(),name='watch'),
    path('watch/<int:pk>',WatchViewDetails.as_view(),name='watchDetails'),
    path('register/', RegisterView.as_view(), name='register'),
    path('user/',UserView.as_view(),name='user')
] +static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)