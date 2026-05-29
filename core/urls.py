from django.urls import path

from core import views

app_name='core'

urlpatterns = [
    path('', views.home, name='home'),
    path('<int:registration_id>/student/', views.student, name='student'),
    path('absence_analytic/', views.absence_analytic, name='absence_analytic'),
]