"""
URL configuration for portfolio_site2 project.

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
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),

    # your app urls
    path('', include('main.urls')),   # or whatever your app url include is

    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),


    # add built-in auth views (login, logout, password reset, change, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    # Add these two lines to serve static files
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    # Keep your existing media configuration
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
