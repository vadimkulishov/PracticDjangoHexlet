from django.urls import path
from .views import article_create

urlpatterns = [
    path('create/', article_create, name='article_create'),
]
