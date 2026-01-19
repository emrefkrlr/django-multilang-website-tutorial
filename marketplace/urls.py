from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create_job, name='create_job'),
    path('job/<int:pk>/', views.job_detail, name='job_detail'), # Yeni eklendi
    path('job-autocomplete/', views.job_autocomplete, name='job-autocomplete'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
]