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


# ---- Users ----
class UserForm(forms.ModelForm):
    password = forms.CharField(label='密码', widget=forms.PasswordInput(attrs={
        'class': 'form-control', 'placeholder': '留空不修改'
    }), required=False)

    class Meta:
        model = User
        fields = ['username', 'role', 'status']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


# ---- Teachers ----
class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'
        widgets = {f.name: forms.TextInput(attrs={'class': 'form-control'})
                   for f in Teacher._meta.fields}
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


# ---- Students ----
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


# ---- Projects ----
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = '__all__'
        widgets = {
            'project_name': forms.TextInput(attrs={'class': 'form-control'}),
            'leader_name': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ---- Theses ----
class ThesisForm(forms.ModelForm):
    class Meta:
        model = Thesis
        fields = '__all__'
        widgets = {
            'student_no': forms.TextInput(attrs={'class': 'form-control'}),
            'student_name': forms.TextInput(attrs={'class': 'form-control'}),
            'thesis_title': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ---- Patents ----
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


# ---- Textbooks ----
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


# ---- Courses ----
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


# ---- Books ----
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


# ---- Borrow Records ----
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
                                             ('已拒绝', '已拒绝'), ('已归还', '已归还')]),
            'book_code': forms.TextInput(attrs={'class': 'form-control'}),
            'borrower_name': forms.TextInput(attrs={'class': 'form-control'}),
            'book_name': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ---- Achievements ----
class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        fields = '__all__'
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-select'},
                                  choices=[('', '---'), ('论文', '论文'), ('专利', '专利'),
                                           ('教学成果', '教学成果'), ('科研项目', '科研项目')]),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
            'level': forms.Select(attrs={'class': 'form-select'},
                                   choices=[('', '---'), ('国家级', '国家级'),
                                            ('省部级', '省部级'), ('校级', '校级')]),
        }


# ---- Download Resources ----
class DownloadResourceForm(forms.ModelForm):
    class Meta:
        model = DownloadResource
        fields = '__all__'
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'resource_name': forms.TextInput(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-select'},
                                  choices=[('', '---'), ('课件', '课件'), ('论文', '论文'),
                                           ('软件', '软件'), ('文档', '文档')]),
            'file_path': forms.TextInput(attrs={'class': 'form-control'}),
            'upload_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }


# ---- News ----
class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = '__all__'
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-select'},
                                  choices=[('', '---'), ('新闻动态', '新闻动态'),
                                           ('通知公告', '通知公告'), ('学术活动', '学术活动')]),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'publish_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }
