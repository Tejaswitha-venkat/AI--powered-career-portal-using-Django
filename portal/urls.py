from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('job/<int:pk>/', views.job_detail, name='job_detail'),
    path('resume/upload/', views.resume_upload, name='resume_upload'),
    path('ai/recommendations/', views.ai_recommendations, name='ai_recommendations'),
]