from .views import AttendanceViews, AttendanceSelfViews
from rest_framework.routers import DefaultRouter
from django.urls import path, include



router = DefaultRouter()
router.register(r"attendance", AttendanceViews, basename="attendance")
router.register(r"attendance-self", AttendanceSelfViews, basename="attendance-self")

urlpatterns = [
    path('', include(router.urls))
]
