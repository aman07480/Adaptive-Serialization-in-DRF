from django.urls import path
from .views import AdaptiveProductView

urlpatterns = [
    path("products/", AdaptiveProductView.as_view()),
]
