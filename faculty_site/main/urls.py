from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'),
    path('programs/', views.programs_list, name='programs_list'),
    path('programs/<int:id>/', views.program_detail, name='program_detail'),
    path('departments/', views.departments_list, name='departments_list'),
    path('departments/<int:id>/', views.department_detail, name='department_detail'),
]
