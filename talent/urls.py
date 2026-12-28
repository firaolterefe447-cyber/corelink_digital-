from django.urls import path
from . import views

urlpatterns = [
    path('', views.talent_list, name='talent_list'),
    path('talent/<int:talent_id>/', views.talent_detail, name='talent_detail'),
    path('work/<int:work_id>/', views.talent_work_detail, name='talent_work_detail'),
]
