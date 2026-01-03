from .views import EmployeeViewSet
from rest_framework.routers import DefaultRouter
from django.urls import path, include


router = DefaultRouter()

router.register(r"", EmployeeViewSet, basename="employee")

urlpatterns = [
    path('', include(router.urls))
]
