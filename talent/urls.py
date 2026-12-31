from django.urls import path
from . import views

urlpatterns = [
    path('', views.talent_list, name='talent_list'),
    path('<int:talent_id>/', views.talent_detail, name='talent_detail'),
    path('work/<int:work_id>/', views.talent_work_detail, name='talent_work_detail'),
    path('join/', views.talent_join, name='talent_join'),
    path('join/success/', views.talent_join_success, name='talent_join_success'),
    path('terms/', views.talent_terms, name='talent_terms'),
    path('privacy/', views.talent_privacy, name='talent_privacy'),
]
