from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import Programviewset, Studentviewset

router = DefaultRouter()
router.register(r'Programs', Programviewset, basename='Program')
router.register(r'Student', Studentviewset, basename='Student')

urlpatterns = [
    path('', include(router.urls)),
]
