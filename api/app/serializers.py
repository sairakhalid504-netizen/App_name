from .models import Program,Student
from rest_framework import serializers

class Programserializers(serializers.ModelSerializer):
    class Meta: 
        model=Program
        fields='__all__'

class Studentserializers(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields='__all__'