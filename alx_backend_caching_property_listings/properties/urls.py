from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PropertyViewset

router = DefaultRouter()
router.register(r"properties", PropertyViewset, basename="properties")

urlpatterns = [
    path("", include(router.urls))
]