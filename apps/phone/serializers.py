from rest_framework import serializers
from .models import Phone

class PhoneSerializers(serializers.Serializer):
  class Meta:
    model = Phone
    fields = ['name', 'price', 'color', 'bio']
    only_read_fields = ['created_at']
  
