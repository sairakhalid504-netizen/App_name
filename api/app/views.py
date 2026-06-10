from django.shortcuts import render
from django.shortcuts import render
from rest_framework import viewsets
from .models import Program, Student
from .serializers import Programserializers,Studentserializers

class Programviewset(viewsets.ModelViewSet):
    queryset=Program.objects.all()
    serializer_class=Programserializers

class Studentviewset(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=Studentserializers 
