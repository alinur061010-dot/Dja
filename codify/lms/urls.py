from django.contrib import admin
from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
      path('student/', views.info_student, name='student'),
      path('task/', views.task_info, name='task'),
      path('visit/', views.visit_info, name='visit'),
      path('student/<int:pk>/', views.student_detail, name='student_detail'),
      path('rating/', views.student_rating, name='student_rating'),
      path('add_student/', views.add_student, name='add_student'),
      path('add_task/', views.add_task, name='add_task'),
      path('add_visit/', views.add_visit, name='add_visit'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
