from django.urls import path
from .views import ReviewAPI,ContactAPI

urlpatterns = [
    path('reviews/', ReviewAPI.as_view(), name='reviews_api'),#review
    path('contact/', ContactAPI.as_view(), name='contact-api'),
]

