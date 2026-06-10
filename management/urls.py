"""URL routing"""
from django.urls import path
from .views import *

urlpatterns = [
    # Auth
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    # Dashboard
    path('', dashboard, name='home'),
    path('dashboard/', dashboard, name='dashboard'),

    # Users
    path('users/', user_list, name='user_list'),
    path('users/add/', user_add, name='user_add'),
    path('users/<str:pk>/edit/', user_edit, name='user_edit'),
    path('users/<str:pk>/delete/', user_delete, name='user_delete'),

    # Teachers
    path('teachers/', teacher_list, name='teacher_list'),
    path('teachers/add/', teacher_add, name='teacher_add'),
    path('teachers/<str:pk>/', teacher_detail, name='teacher_detail'),
    path('teachers/<str:pk>/edit/', teacher_edit, name='teacher_edit'),
    path('teachers/<str:pk>/delete/', teacher_delete, name='teacher_delete'),

    # Students
    path('students/', student_list, name='student_list'),
    path('students/add/', student_add, name='student_add'),
    path('students/<str:pk>/', student_detail, name='student_detail'),
    path('students/<str:pk>/edit/', student_edit, name='student_edit'),
    path('students/<str:pk>/delete/', student_delete, name='student_delete'),

    # Projects
    path('projects/', project_list, name='project_list'),
    path('projects/add/', project_add, name='project_add'),
    path('projects/<str:pk>/', project_detail, name='project_detail'),
    path('projects/<str:pk>/edit/', project_edit, name='project_edit'),
    path('projects/<str:pk>/delete/', project_delete, name='project_delete'),

    # Theses
    path('theses/', thesis_list, name='thesis_list'),
    path('theses/add/', thesis_add, name='thesis_add'),
    path('theses/<str:pk>/edit/', thesis_edit, name='thesis_edit'),
    path('theses/<str:pk>/delete/', thesis_delete, name='thesis_delete'),

    # Patents
    path('patents/', patent_list, name='patent_list'),
    path('patents/add/', patent_add, name='patent_add'),
    path('patents/<str:pk>/edit/', patent_edit, name='patent_edit'),
    path('patents/<str:pk>/delete/', patent_delete, name='patent_delete'),

    # Textbooks
    path('textbooks/', textbook_list, name='textbook_list'),
    path('textbooks/add/', textbook_add, name='textbook_add'),
    path('textbooks/<str:pk>/edit/', textbook_edit, name='textbook_edit'),
    path('textbooks/<str:pk>/delete/', textbook_delete, name='textbook_delete'),

    # Courses
    path('courses/', course_list, name='course_list'),
    path('courses/add/', course_add, name='course_add'),
    path('courses/<str:pk>/edit/', course_edit, name='course_edit'),
    path('courses/<str:pk>/delete/', course_delete, name='course_delete'),

    # Achievements
    path('achievements/', achievement_list, name='achievement_list'),
    path('achievements/add/', achievement_add, name='achievement_add'),
    path('achievements/<str:pk>/edit/', achievement_edit, name='achievement_edit'),
    path('achievements/<str:pk>/delete/', achievement_delete, name='achievement_delete'),

    # Books
    path('books/', book_list, name='book_list'),
    path('books/add/', book_add, name='book_add'),
    path('books/<str:pk>/edit/', book_edit, name='book_edit'),
    path('books/<str:pk>/delete/', book_delete, name='book_delete'),

    # Borrow Records
    path('borrows/', borrow_list, name='borrow_list'),
    path('borrows/add/', borrow_add, name='borrow_add'),
    path('borrows/<str:pk>/approve/', borrow_approve, name='borrow_approve'),
    path('borrows/<str:pk>/reject/', borrow_reject, name='borrow_reject'),
    path('borrows/<str:pk>/return/', borrow_return, name='borrow_return'),
    path('borrows/<str:pk>/delete/', borrow_delete, name='borrow_delete'),

    # News
    path('news/', news_list, name='news_list'),
    path('news/add/', news_add, name='news_add'),
    path('news/<str:pk>/edit/', news_edit, name='news_edit'),
    path('news/<str:pk>/delete/', news_delete, name='news_delete'),

    # Download Resources
    path('downloads/', download_list, name='download_list'),
    path('downloads/upload/', download_upload, name='download_upload'),
    path('downloads/<str:pk>/edit/', download_edit, name='download_edit'),
    path('downloads/<str:pk>/delete/', download_delete, name='download_delete'),
]
