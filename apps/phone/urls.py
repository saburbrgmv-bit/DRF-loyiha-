from django.urls import path
from .views import *

urlpatterns = [
  path('', PhoneViewSet.as_view(), ),
  path('phone/create/', PhoneCreateView.as_view(), ),
  path('phone/update/<int:pk>/', PhoneUpdateView.as_view(), ),
  path('phone/delete/<int:pk>/', PhoneDeleteView.as_view(), ),
]