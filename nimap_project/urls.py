"""
URL configuration for nimap_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]"""

"""from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken import views as drf_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Token authentication endpoint
    path('api-token-auth/', drf_views.obtain_auth_token),

    # Include your core app URLs
    path('api/', include('core.urls')),  # all client/project APIs will be under /api/
]
"""
from django.http import HttpResponse

from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken import views
def home(request):
    return HttpResponse("Welcome to Nimap API")


"""urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
    path('api-token-auth/', views.obtain_auth_token),
]"""
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-token-auth/', views.obtain_auth_token),
    path('api/', include('core.urls')),
    path('', home),  # <- root URL
]



