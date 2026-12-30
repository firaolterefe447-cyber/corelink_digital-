"""
URL configuration for corelink_digital project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from talent import views as talent_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("talent/", include("talent.urls")),
    path("join/", talent_views.talent_join, name="join"),
    path("join/success/", talent_views.talent_join_success, name="join_success"),
    path("terms/", talent_views.talent_terms, name="terms"),
    path("privacy/", talent_views.talent_privacy, name="privacy"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
