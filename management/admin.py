"""Admin configuration"""
from django.contrib import admin
from .models import (User, Teacher, Student, Project, Thesis, Patent,
                     Textbook, Course, Book, BorrowRecord, Achievement,
                     DownloadResource, News)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'username', 'role', 'status']
    list_filter = ['role', 'status']
    search_fields = ['username']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher_id', 'name', 'job_no', 'title', 'tutor_qualification', 'college']
    list_filter = ['title', 'teacher_type', 'teacher_status']
    search_fields = ['name', 'job_no']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'name', 'student_no', 'student_type', 'tutor_name', 'grade', 'student_status']
    list_filter = ['student_type', 'grade', 'student_status']
    search_fields = ['name', 'student_no']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['project_id', 'project_name', 'leader_name']
    search_fields = ['project_name', 'leader_name']


@admin.register(Thesis)
class ThesisAdmin(admin.ModelAdmin):
    list_display = ['thesis_id', 'thesis_title', 'student_name', 'student_no']
    search_fields = ['thesis_title', 'student_name', 'student_no']


@admin.register(Patent)
class PatentAdmin(admin.ModelAdmin):
    list_display = ['patent_id', 'patent_name', 'patent_type', 'patent_status', 'application_date']
    list_filter = ['patent_type', 'patent_status']
    search_fields = ['patent_name', 'application_no']


@admin.register(Textbook)
class TextbookAdmin(admin.ModelAdmin):
    list_display = ['textbook_id', 'textbook_name', 'author', 'isbn', 'publisher']
    search_fields = ['textbook_name', 'author', 'isbn']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_id', 'course_code', 'course_name', 'course_nature', 'main_teacher']
    list_filter = ['course_nature', 'student_level']
    search_fields = ['course_name', 'course_code', 'main_teacher']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['book_id', 'book_code', 'book_name', 'author', 'publish_year', 'status']
    list_filter = ['status']
    search_fields = ['book_name', 'book_code', 'author']


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ['borrow_id', 'borrower_name', 'book_name', 'borrow_date', 'due_date', 'status']
    list_filter = ['status']
    search_fields = ['borrower_name', 'book_name', 'book_code']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['achievement_id', 'name', 'user', 'type', 'year', 'level']
    list_filter = ['type', 'year', 'level']
    search_fields = ['name']


@admin.register(DownloadResource)
class DownloadResourceAdmin(admin.ModelAdmin):
    list_display = ['resource_id', 'resource_name', 'user', 'type', 'upload_date']
    list_filter = ['type']
    search_fields = ['resource_name']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['news_id', 'title', 'user', 'type', 'publish_date']
    list_filter = ['type']
    search_fields = ['title']
