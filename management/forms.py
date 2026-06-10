"""Forms for all modules"""
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import *


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='用户名', widget=forms.TextInput(attrs={
        'class': 'form-control', 'placeholder': '请输入用户名'
    }))
    password = forms.CharField(label='密码', widget=forms.PasswordInput(attrs={
        'class': 'form-control', 'placeholder': '请输入密码'
    }))


class UserForm(forms.ModelForm):
    password = forms.CharField(label='密码', widget=forms.PasswordInput(attrs={
        'class': 'form-control', 'placeholder': '留空不修改'
    }), required=False)
    
    class Meta:
        model = User
        fields = ['username', 'role', 'email', 'phone', 'status']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-select'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'
        widgets = {f.name: forms.TextInput(attrs={'class': 'form-control'}) 
                   for f in Teacher._meta.fields if f.name not in ['teacher_id']}
        widgets['gender'] = forms.Select(attrs={'class': 'form-select'}, 
                                          choices=[('', '---'), ('男', '男'), ('女', '女')])
        widgets['teacher_type'] = forms.Select(attrs={'class': 'form-select'},
                                                choices=[('', '---'), ('全职', '全职'), ('兼职', '兼职')])
        widgets['title'] = forms.Select(attrs={'class': 'form-select'},
                                         choices=[('', '---'), ('教授', '教授'), ('副教授', '副教授'),
                                                  ('讲师', '讲师'), ('助教', '助教')])
        widgets['tutor_qualification'] = forms.Select(attrs={'class': 'form-select'},
                                                       choices=[('', '---'), ('博导', '博导'), ('硕导', '硕导')])
        widgets['teacher_status'] = forms.Select(attrs={'class': 'form-select'},
                                                  choices=[('', '---'), ('在职', '在职'), ('离职', '离职'), ('退休', '退休')])


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'student_no': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}, choices=[('', '---'), ('男', '男'), ('女', '女')]),
            'student_type': forms.Select(attrs={'class': 'form-select'},
                                          choices=[('', '---'), ('本科', '本科'), ('硕士', '硕士'), ('博士', '博士')]),
            'enrollment_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'grade': forms.NumberInput(attrs={'class': 'form-control'}),
            'tutor_name': forms.TextInput(attrs={'class': 'form-control'}),
            'graduation_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'student_status': forms.Select(attrs={'class': 'form-select'},
                                            choices=[('', '---'), ('在读', '在读'), ('毕业', '毕业'), ('肄业', '肄业')]),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        for name, field in list(widgets.items()):
            if isinstance(field, (forms.TextInput, forms.NumberInput, forms.Textarea)):
                pass


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = '__all__'
        widgets = {
            'project_name': forms.TextInput(attrs={'class': 'form-control'}),
            'leader_name': forms.TextInput(attrs={'class': 'form-control'}),
        }


class ProjectMemberForm(forms.ModelForm):
    class Meta:
        model = ProjectMember
        fields = '__all__'
        widgets = {
            'project': forms.Select(attrs={'class': 'form-select'}),
            'user': forms.Select(attrs={'class': 'form-select'}),
            'role_in_project': forms.TextInput(attrs={'class': 'form-control'}),
            'join_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }


class ThesisForm(forms.ModelForm):
    class Meta:
        model = Thesis
        fields = '__all__'
        widgets = {
            'student_no': forms.TextInput(attrs={'class': 'form-control'}),
            'student_name': forms.TextInput(attrs={'class': 'form-control'}),
            'thesis_title': forms.TextInput(attrs={'class': 'form-control'}),
        }


class PatentForm(forms.ModelForm):
    class Meta:
        model = Patent
        fields = '__all__'
        widgets = {
            'seq_no': forms.NumberInput(attrs={'class': 'form-control'}),
            'patent_name': forms.TextInput(attrs={'class': 'form-control'}),
            'patent_type': forms.Select(attrs={'class': 'form-select'},
                                         choices=[('', '---'), ('发明专利', '发明专利'),
                                                  ('实用新型', '实用新型'), ('外观设计', '外观设计')]),
            'application_no': forms.TextInput(attrs={'class': 'form-control'}),
            'application_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'applicant': forms.TextInput(attrs={'class': 'form-control'}),
            'inventors': forms.TextInput(attrs={'class': 'form-control'}),
            'patent_status': forms.Select(attrs={'class': 'form-select'},
                                           choices=[('', '---'), ('申请中', '申请中'),
                                                    ('已授权', '已授权'), ('驳回', '驳回')]),
            'authorization_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }


class TextbookForm(forms.ModelForm):
    class Meta:
        model = Textbook
        fields = '__all__'
        widgets = {
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'textbook_name': forms.TextInput(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'publisher': forms.TextInput(attrs={'class': 'form-control'}),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'
        widgets = {
            'course_code': forms.TextInput(attrs={'class': 'form-control'}),
            'course_name': forms.TextInput(attrs={'class': 'form-control'}),
            'course_nature': forms.Select(attrs={'class': 'form-select'},
                                           choices=[('', '---'), ('必修', '必修'), ('选修', '选修')]),
            'student_level': forms.Select(attrs={'class': 'form-select'},
                                           choices=[('', '---'), ('本科', '本科'), ('硕士', '硕士'), ('博士', '博士')]),
            'teaching_time': forms.TextInput(attrs={'class': 'form-control'}),
            'main_teacher': forms.TextInput(attrs={'class': 'form-control'}),
        }


class TeachingAchievementForm(forms.ModelForm):
    class Meta:
        model = TeachingAchievement
        fields = '__all__'
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'}),
            'teacher': forms.Select(attrs={'class': 'form-select'}),
            'achievement_type': forms.Select(attrs={'class': 'form-select'},
                                              choices=[('', '---'), ('教学奖', '教学奖'),
                                                       ('教改项目', '教改项目'), ('课程建设', '课程建设')]),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'
        widgets = {
            'book_code': forms.TextInput(attrs={'class': 'form-control'}),
            'book_name': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'publish_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'},
                                    choices=[('在馆', '在馆'), ('借出', '借出'), ('下架', '下架')]),
        }


class BorrowRecordForm(forms.ModelForm):
    class Meta:
        model = BorrowRecord
        fields = '__all__'
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'book': forms.Select(attrs={'class': 'form-select'}),
            'borrow_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'due_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'return_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'status': forms.Select(attrs={'class': 'form-select'},
                                    choices=[('待审核', '待审核'), ('已批准', '已批准'),
                                             ('已拒绝', '已拒绝'), ('已归还', '已归还'), ('超期', '超期')]),
            'book_code': forms.TextInput(attrs={'class': 'form-control'}),
            'borrower_name': forms.TextInput(attrs={'class': 'form-control'}),
            'book_name': forms.TextInput(attrs={'class': 'form-control'}),
        }


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = '__all__'
        widgets = {
            'column': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'publish_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'is_published': forms.Select(attrs={'class': 'form-select'},
                                          choices=[('是', '是'), ('否', '否')]),
        }


class DownloadCategoryForm(forms.ModelForm):
    class Meta:
        model = DownloadCategory
        fields = '__all__'
        widgets = {
            'category_name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class DownloadFileForm(forms.ModelForm):
    class Meta:
        model = DownloadFile
        fields = '__all__'
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'file_name': forms.TextInput(attrs={'class': 'form-control'}),
            'file_path': forms.TextInput(attrs={'class': 'form-control'}),
            'file_size': forms.NumberInput(attrs={'class': 'form-control'}),
            'upload_user': forms.Select(attrs={'class': 'form-select'}),
            'upload_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'permission_level': forms.Select(attrs={'class': 'form-select'}),
        }


class WebsiteColumnForm(forms.ModelForm):
    class Meta:
        model = WebsiteColumn
        fields = '__all__'
        widgets = {
            'column_name': forms.TextInput(attrs={'class': 'form-control'}),
            'parent': forms.Select(attrs={'class': 'form-select'}),
            'sort_order': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_visible': forms.Select(attrs={'class': 'form-select'}, choices=[('是', '是'), ('否', '否')]),
        }


class SignInRecordForm(forms.ModelForm):
    class Meta:
        model = SignInRecord
        fields = '__all__'
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'sign_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'sign_in_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'sign_out_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }
