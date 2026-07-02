from django.shortcuts import render
from django.contrib.auth.views import LoginView

# Create your views here.
class manager_login(LoginView):
    template_name = 'manager/manager_login.html'
