from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

# Create your views here.
class manager_login(LoginView):
    template_name = 'manager/manager_login.html'


class manager_dashboard(LoginRequiredMixin, TemplateView):
    template_name = "manager/dashboard.html"