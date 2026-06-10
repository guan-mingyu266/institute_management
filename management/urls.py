"""App URL routing — all module endpoints"""
from django.urls import path
from .views.auth import login_view, logout_view
from .views.dashboard import dashboard
from .views.users import user_list, user_add, user_edit, user_delete
from .views.teachers import teacher_list, teacher_add, teacher_edit, teacher_detail, teacher_delete
from .views.students import student_list, student_add, student_edit, student_detail, student_delete
from .views.projects import (project_list, project_add, project_edit, project_detail, project_delete,
                             project_member_add, project_member_delete)
from .views.achievements import (
    thesis_list, thesis_add, thesis_edit, thesis_delete,
    patent_list, patent_add, patent_edit, patent_delete,
    textbook_list, textbook_add, textbook_edit, textbook_delete,
    course_list, course_add, course_edit, course_delete,
    achievement_list, achievement_add, achievement_edit, achievement_delete,
)
from .views.books import (book_list, book_add, book_edit, book_delete,
                          borrow_list, borrow_add, borrow_approve, borrow_reject,
                          borrow_return, borrow_delete)
from .views.content import (article_list, article_add, article_edit, article_delete,
                            column_list, column_add, column_edit, column_delete)
from .views.downloads import (download_list, download_upload, download_edit, download_delete,
                              download_category_list, download_category_add,
                              download_category_edit, download_category_delete)
from .views.signin import signin_list, signin_do

urlpatterns = [
    # ---- Auth ----
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    # ---- Dashboard ----
    path('', dashboard, name='home'),
    path('dashboard/', dashboard, name='dashboard'),

    # ---- Users ----
    path('users/', user_list, name='user_list'),
    path('users/add/', user_add, name='user_add'),
    path('users/<str:pk>/edit/', user_edit, name='user_edit'),
    path('users/<str:pk>/delete/', user_delete, name='user_delete'),

    # ---- Teachers ----
    path('teachers/', teacher_list, name='teacher_list'),
    path('teachers/add/', teacher_add, name='teacher_add'),
    path('teachers/<str:pk>/', teacher_detail, name='teacher_detail'),
    path('teachers/<str:pk>/edit/', teacher_edit, name='teacher_edit'),
    path('teachers/<str:pk>/delete/', teacher_delete, name='teacher_delete'),

    # ---- Students ----
    path('students/', student_list, name='student_list'),
    path('students/add/', student_add, name='student_add'),
    path('students/<str:pk>/', student_detail, name='student_detail'),
    path('students/<str:pk>/edit/', student_edit, name='student_edit'),
    path('students/<str:pk>/delete/', student_delete, name='student_delete'),

    # ---- Projects ----
    path('projects/', project_list, name='project_list'),
    path('projects/add/', project_add, name='project_add'),
    path('projects/<str:pk>/', project_detail, name='project_detail'),
    path('projects/<str:pk>/edit/', project_edit, name='project_edit'),
    path('projects/<str:pk>/delete/', project_delete, name='project_delete'),
    path('projects/<str:project_id>/members/add/', project_member_add, name='project_member_add'),
    path('projects/<str:project_id>/members/<str:pk>/delete/', project_member_delete, name='project_member_delete'),

    # ---- Theses ----
    path('theses/', thesis_list, name='thesis_list'),
    path('theses/add/', thesis_add, name='thesis_add'),
    path('theses/<str:pk>/edit/', thesis_edit, name='thesis_edit'),
    path('theses/<str:pk>/delete/', thesis_delete, name='thesis_delete'),

    # ---- Patents ----
    path('patents/', patent_list, name='patent_list'),
    path('patents/add/', patent_add, name='patent_add'),
    path('patents/<str:pk>/edit/', patent_edit, name='patent_edit'),
    path('patents/<str:pk>/delete/', patent_delete, name='patent_delete'),

    # ---- Textbooks ----
    path('textbooks/', textbook_list, name='textbook_list'),
    path('textbooks/add/', textbook_add, name='textbook_add'),
    path('textbooks/<str:pk>/edit/', textbook_edit, name='textbook_edit'),
    path('textbooks/<str:pk>/delete/', textbook_delete, name='textbook_delete'),

    # ---- Courses ----
    path('courses/', course_list, name='course_list'),
    path('courses/add/', course_add, name='course_add'),
    path('courses/<str:pk>/edit/', course_edit, name='course_edit'),
    path('courses/<str:pk>/delete/', course_delete, name='course_delete'),

    # ---- Teaching Achievements ----
    path('achievements/', achievement_list, name='achievement_list'),
    path('achievements/add/', achievement_add, name='achievement_add'),
    path('achievements/<str:pk>/edit/', achievement_edit, name='achievement_edit'),
    path('achievements/<str:pk>/delete/', achievement_delete, name='achievement_delete'),

    # ---- Books ----
    path('books/', book_list, name='book_list'),
    path('books/add/', book_add, name='book_add'),
    path('books/<str:pk>/edit/', book_edit, name='book_edit'),
    path('books/<str:pk>/delete/', book_delete, name='book_delete'),

    # ---- Borrow Records ----
    path('borrows/', borrow_list, name='borrow_list'),
    path('borrows/add/', borrow_add, name='borrow_add'),
    path('borrows/<str:pk>/approve/', borrow_approve, name='borrow_approve'),
    path('borrows/<str:pk>/reject/', borrow_reject, name='borrow_reject'),
    path('borrows/<str:pk>/return/', borrow_return, name='borrow_return'),
    path('borrows/<str:pk>/delete/', borrow_delete, name='borrow_delete'),

    # ---- Articles ----
    path('articles/', article_list, name='article_list'),
    path('articles/add/', article_add, name='article_add'),
    path('articles/<str:pk>/edit/', article_edit, name='article_edit'),
    path('articles/<str:pk>/delete/', article_delete, name='article_delete'),

    # ---- Website Columns ----
    path('columns/', column_list, name='column_list'),
    path('columns/add/', column_add, name='column_add'),
    path('columns/<str:pk>/edit/', column_edit, name='column_edit'),
    path('columns/<str:pk>/delete/', column_delete, name='column_delete'),

    # ---- Downloads ----
    path('downloads/', download_list, name='download_list'),
    path('downloads/upload/', download_upload, name='download_upload'),
    path('downloads/<str:pk>/edit/', download_edit, name='download_edit'),
    path('downloads/<str:pk>/delete/', download_delete, name='download_delete'),

    # ---- Download Categories ----
    path('download-categories/', download_category_list, name='download_category_list'),
    path('download-categories/add/', download_category_add, name='download_category_add'),
    path('download-categories/<str:pk>/edit/', download_category_edit, name='download_category_edit'),
    path('download-categories/<str:pk>/delete/', download_category_delete, name='download_category_delete'),

    # ---- Sign-in ----
    path('signins/', signin_list, name='signin_list'),
    path('signins/do/', signin_do, name='signin_do'),
]
