"""Admin configuration for all models"""
from django.contrib import admin
from .models import (
    User, Teacher, Student, Project, ProjectMember,
    Thesis, Patent, Textbook, Course, TeachingAchievement,
    Book, BorrowRecord, Article, WebsiteColumn,
    DownloadCategory, DownloadFile, SignInRecord
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'username', 'role', 'email', 'status', 'last_login']
    list_filter = ['role', 'status']
    search_fields = ['username', 'email']
    list_per_page = 20


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher_id', 'name', 'job_no', 'title', 'tutor_qualification', 'college']
    list_filter = ['title', 'teacher_type', 'teacher_status']
    search_fields = ['name', 'job_no']
    list_per_page = 20


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'name', 'student_no', 'student_type', 'tutor_name', 'grade', 'student_status']
    list_filter = ['student_type', 'grade', 'student_status']
    search_fields = ['name', 'student_no']
    list_per_page = 20


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['project_id', 'project_name', 'leader_name']
    search_fields = ['project_name', 'leader_name']
    list_per_page = 20


@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    list_display = ['member_id', 'project', 'user', 'role_in_project']
    list_filter = ['role_in_project']
    search_fields = ['project__project_name', 'user__username']


@admin.register(Thesis)
class ThesisAdmin(admin.ModelAdmin):
    list_display = ['thesis_id', 'thesis_title', 'student_name', 'student_no']
    search_fields = ['thesis_title', 'student_name', 'student_no']
    list_per_page = 20


@admin.register(Patent)
class PatentAdmin(admin.ModelAdmin):
    list_display = ['patent_id', 'patent_name', 'patent_type', 'patent_status', 'application_date']
    list_filter = ['patent_type', 'patent_status']
    search_fields = ['patent_name', 'application_no']
    list_per_page = 20


@admin.register(Textbook)
class TextbookAdmin(admin.ModelAdmin):
    list_display = ['textbook_id', 'textbook_name', 'author', 'isbn', 'publisher']
    search_fields = ['textbook_name', 'author', 'isbn']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_id', 'course_code', 'course_name', 'course_nature', 'main_teacher']
    list_filter = ['course_nature', 'student_level']
    search_fields = ['course_name', 'course_code', 'main_teacher']


@admin.register(TeachingAchievement)
class TeachingAchievementAdmin(admin.ModelAdmin):
    list_display = ['achievement_id', 'achievement_type', 'course', 'teacher', 'year']
    list_filter = ['achievement_type', 'year']
    search_fields = ['description']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['book_id', 'book_code', 'book_name', 'author', 'publish_year', 'status']
    list_filter = ['status']
    search_fields = ['book_name', 'book_code', 'author']
    list_per_page = 20


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ['borrow_id', 'borrower_name', 'book_name', 'borrow_date', 'due_date', 'status']
    list_filter = ['status']
    search_fields = ['borrower_name', 'book_name', 'book_code']
    list_per_page = 20


@admin.register(WebsiteColumn)
class WebsiteColumnAdmin(admin.ModelAdmin):
    list_display = ['column_id', 'column_name', 'parent', 'sort_order', 'is_visible']
    list_filter = ['is_visible']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['article_id', 'title', 'column', 'author', 'publish_date', 'is_published', 'clicks']
    list_filter = ['is_published', 'column']
    search_fields = ['title', 'author']


@admin.register(DownloadCategory)
class DownloadCategoryAdmin(admin.ModelAdmin):
    list_display = ['category_id', 'category_name']


@admin.register(DownloadFile)
class DownloadFileAdmin(admin.ModelAdmin):
    list_display = ['file_id', 'file_name', 'category', 'file_size', 'download_count', 'permission_level']
    list_filter = ['permission_level', 'category']
    search_fields = ['file_name']


@admin.register(SignInRecord)
class SignInRecordAdmin(admin.ModelAdmin):
    list_display = ['record_id', 'user', 'sign_date', 'sign_in_time', 'sign_out_time']
    list_filter = ['sign_date']
    search_fields = ['user__username']
    date_hierarchy = 'sign_date'
