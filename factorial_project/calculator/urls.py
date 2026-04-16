from django.urls import path
from . import views

urlpatterns = [
    path('', views.factorial_view, name='factorial'),
]
