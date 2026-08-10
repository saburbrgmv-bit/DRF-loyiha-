from django.shortcuts import render
from .serializers import PhoneSerializers
from .models import Phone
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView


class PhoneViewSet(ListAPIView):
  queryset = Phone.objects.all()
  serializer_class = PhoneSerializers

class PhoneCreateView(CreateAPIView):
  queryset = Phone.objects.all()
  serializer_class = PhoneSerializers

class PhoneUpdateView(UpdateAPIView):
  queryset = Phone.objects.all()
  serializer_class = PhoneSerializers

class PhoneDeleteView(DestroyAPIView):
  queryset = Phone.objects.all()
  serializer_class = PhoneSerializers
