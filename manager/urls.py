from django.urls import path
from . import views

app_name = 'manager'

urlpatterns = [
    path('login/', views.manager_login.as_view(), name="manager_login"),
    path('dashboard/', views.manager_dashboard.as_view(), name='dashboard'),

]