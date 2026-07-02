from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    #shops
    path('shops/', include('shops.urls')),

    #manger
    path('manager/', include('manager.urls')),
]