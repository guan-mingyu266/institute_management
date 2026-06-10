"""数据模型 — 精确匹配实验室1数据库表结构"""
import uuid
from django.db import models
from django.contrib.auth.hashers import make_password, check_password


def gen_id(prefix: str) -> str:
    return f"{prefix}{uuid.uuid4().hex[:12]}"


# =============================================================================
# 1. users — 用户表
# =============================================================================
class User(models.Model):
    user_id = models.CharField(max_length=20, primary_key=True, verbose_name='用户ID')
    username = models.CharField(max_length=50, unique=True, verbose_name='用户名')
    password = models.CharField(max_length=255, verbose_name='密码')
    role = models.CharField(max_length=20, verbose_name='角色')
    status = models.CharField(max_length=20, default='正常', verbose_name='状态')
    last_login = models.DateTimeField(blank=True, null=True, verbose_name='最后登录')

    # Django auth compatibility
    is_active = True
    is_anonymous = False
    is_authenticated = True
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['role']

    class Meta:
        db_table = 'users'
        managed = True
        verbose_name = '用户'
        verbose_name_plural = '用户管理'

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    @property
    def is_superuser(self): return self.role == '管理员'

    def has_perm(self, perm, obj=None): return self.role == '管理员'
    def has_module_perms(self, app_label): return True

    def __str__(self):
        return f'{self.username} ({self.role})'


# =============================================================================
# 2. teachers — 教师表
# =============================================================================
class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, primary_key=True, verbose_name='教师ID')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                             db_column='user_id', to_field='user_id', verbose_name='关联用户')
    job_no = models.CharField(max_length=20, unique=True, verbose_name='工号')
    name = models.CharField(max_length=50, verbose_name='姓名')
    gender = models.CharField(max_length=10, blank=True, null=True, verbose_name='性别')
    teacher_type = models.CharField(max_length=20, blank=True, null=True, verbose_name='教师类型')
    title = models.CharField(max_length=20, blank=True, null=True, verbose_name='职称')
    tutor_qualification = models.CharField(max_length=30, blank=True, null=True, verbose_name='导师资格')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='手机')
    college = models.CharField(max_length=100, blank=True, null=True, verbose_name='学院')
    institute_position = models.CharField(max_length=300, blank=True, null=True, verbose_name='研究所职务')
    first_discipline = models.CharField(max_length=100, blank=True, null=True, verbose_name='一级学科')
    second_discipline = models.CharField(max_length=100, blank=True, null=True, verbose_name='二级学科')
    social_part_time = models.CharField(max_length=300, blank=True, null=True, verbose_name='社会兼职')
    college_admin_position = models.CharField(max_length=300, blank=True, null=True, verbose_name='学院行政职务')
    college_academic_position = models.CharField(max_length=300, blank=True, null=True, verbose_name='学院学术职务')
    remark = models.CharField(max_length=300, blank=True, null=True, verbose_name='备注')
    teacher_status = models.CharField(max_length=20, blank=True, null=True, verbose_name='教师状态')
    education = models.CharField(max_length=20, blank=True, null=True, verbose_name='学历')

    class Meta:
        db_table = 'teachers'
        managed = True
        verbose_name = '教师'
        verbose_name_plural = '教师管理'

    def __str__(self):
        return f'{self.name} ({self.job_no})'


# =============================================================================
# 3. students — 学生表
# =============================================================================
class Student(models.Model):
    student_id = models.CharField(max_length=20, primary_key=True, verbose_name='学生ID')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                             db_column='user_id', to_field='user_id', verbose_name='关联用户')
    tutor = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True,
                              db_column='tutor_id', to_field='teacher_id', verbose_name='导师')
    student_no = models.CharField(max_length=20, unique=True, verbose_name='学号')
    name = models.CharField(max_length=50, verbose_name='姓名')
    gender = models.CharField(max_length=10, blank=True, null=True, verbose_name='性别')
    student_type = models.CharField(max_length=30, blank=True, null=True, verbose_name='学生类型')
    enrollment_date = models.DateTimeField(verbose_name='入学日期')
    grade = models.IntegerField(blank=True, null=True, verbose_name='年级')
    tutor_name = models.CharField(max_length=50, blank=True, null=True, verbose_name='导师姓名')
    graduation_date = models.DateTimeField(blank=True, null=True, verbose_name='毕业日期')
    student_status = models.CharField(max_length=20, blank=True, null=True, verbose_name='学生状态')
    remark = models.CharField(max_length=300, blank=True, null=True, verbose_name='备注')

    class Meta:
        db_table = 'students'
        managed = True
        verbose_name = '学生'
        verbose_name_plural = '学生管理'

    def __str__(self):
        return f'{self.name} ({self.student_no})'


# =============================================================================
# 4. projects — 项目表
# =============================================================================
class Project(models.Model):
    project_id = models.CharField(max_length=20, primary_key=True, verbose_name='项目ID')
    project_name = models.CharField(max_length=300, verbose_name='项目名称')
    leader_name = models.CharField(max_length=50, verbose_name='负责人姓名')

    class Meta:
        db_table = 'projects'
        managed = True
        verbose_name = '项目'
        verbose_name_plural = '项目管理'

    def __str__(self):
        return self.project_name


# =============================================================================
# 5. theses — 论文表
# =============================================================================
class Thesis(models.Model):
    thesis_id = models.CharField(max_length=20, primary_key=True, verbose_name='论文ID')
    student_no = models.CharField(max_length=20, verbose_name='学号')
    student_name = models.CharField(max_length=50, blank=True, null=True, verbose_name='学生姓名')
    thesis_title = models.CharField(max_length=500, verbose_name='论文题目')

    class Meta:
        db_table = 'theses'
        managed = True
        verbose_name = '论文'
        verbose_name_plural = '论文管理'

    def __str__(self):
        return self.thesis_title


# =============================================================================
# 6. patents — 专利表
# =============================================================================
class Patent(models.Model):
    patent_id = models.CharField(max_length=20, primary_key=True, verbose_name='专利ID')
    seq_no = models.IntegerField(blank=True, null=True, verbose_name='序号')
    patent_name = models.CharField(max_length=500, verbose_name='专利名称')
    patent_type = models.CharField(max_length=50, blank=True, null=True, verbose_name='专利类型')
    application_no = models.CharField(max_length=100, unique=True, verbose_name='申请号')
    application_date = models.DateTimeField(blank=True, null=True, verbose_name='申请日期')
    applicant = models.CharField(max_length=300, blank=True, null=True, verbose_name='申请人')
    inventors = models.CharField(max_length=1000, blank=True, null=True, verbose_name='发明人')
    patent_status = models.CharField(max_length=50, blank=True, null=True, verbose_name='专利状态')
    authorization_date = models.DateTimeField(blank=True, null=True, verbose_name='授权日期')

    class Meta:
        db_table = 'patents'
        managed = True
        verbose_name = '专利'
        verbose_name_plural = '专利管理'

    def __str__(self):
        return self.patent_name


# =============================================================================
# 7. textbooks — 教材表
# =============================================================================
class Textbook(models.Model):
    textbook_id = models.CharField(max_length=20, primary_key=True, verbose_name='教材ID')
    author = models.CharField(max_length=300, blank=True, null=True, verbose_name='作者')
    textbook_name = models.CharField(max_length=300, verbose_name='教材名称')
    isbn = models.CharField(max_length=30, blank=True, null=True, verbose_name='ISBN')
    publisher = models.CharField(max_length=200, blank=True, null=True, verbose_name='出版社')

    class Meta:
        db_table = 'textbooks'
        managed = True
        verbose_name = '教材'
        verbose_name_plural = '教材管理'

    def __str__(self):
        return self.textbook_name


# =============================================================================
# 8. courses — 课程表
# =============================================================================
class Course(models.Model):
    course_id = models.CharField(max_length=20, primary_key=True, verbose_name='课程ID')
    course_code = models.CharField(max_length=30, unique=True, verbose_name='课程编号')
    course_name = models.CharField(max_length=200, verbose_name='课程名称')
    course_nature = models.CharField(max_length=20, blank=True, null=True, verbose_name='课程性质')
    student_level = models.CharField(max_length=20, blank=True, null=True, verbose_name='学生层次')
    teaching_time = models.CharField(max_length=50, blank=True, null=True, verbose_name='授课时间')
    main_teacher = models.CharField(max_length=200, blank=True, null=True, verbose_name='主讲教师')

    class Meta:
        db_table = 'courses'
        managed = True
        verbose_name = '课程'
        verbose_name_plural = '课程管理'

    def __str__(self):
        return self.course_name


# =============================================================================
# 9. books — 图书表
# =============================================================================
class Book(models.Model):
    book_id = models.CharField(max_length=20, primary_key=True, verbose_name='图书ID')
    book_code = models.CharField(max_length=7, unique=True, verbose_name='图书编号')
    book_name = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=200, blank=True, null=True, verbose_name='作者')
    publish_year = models.IntegerField(blank=True, null=True, verbose_name='出版年份')
    status = models.CharField(max_length=20, default='在馆', verbose_name='状态')

    class Meta:
        db_table = 'books'
        managed = True
        verbose_name = '图书'
        verbose_name_plural = '图书管理'

    def __str__(self):
        return self.book_name


# =============================================================================
# 10. borrow_records — 借阅记录表
# =============================================================================
class BorrowRecord(models.Model):
    borrow_id = models.CharField(max_length=20, primary_key=True, verbose_name='借阅ID')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                             db_column='user_id', to_field='user_id', verbose_name='借阅人')
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True, blank=True,
                             db_column='book_id', to_field='book_id', verbose_name='图书')
    borrow_date = models.DateTimeField(blank=True, null=True, verbose_name='借阅日期')
    due_date = models.DateTimeField(blank=True, null=True, verbose_name='应还日期')
    return_date = models.DateTimeField(blank=True, null=True, verbose_name='归还日期')
    status = models.CharField(max_length=20, default='待审核', verbose_name='状态')
    book_code = models.CharField(max_length=20, blank=True, null=True, verbose_name='图书编号')
    borrower_name = models.CharField(max_length=50, blank=True, null=True, verbose_name='借阅人姓名')
    book_name = models.CharField(max_length=300, blank=True, null=True, verbose_name='书名')

    class Meta:
        db_table = 'borrow_records'
        managed = True
        verbose_name = '借阅记录'
        verbose_name_plural = '借阅记录管理'

    def __str__(self):
        return f'{self.borrower_name} - {self.book_name}'


# =============================================================================
# 11. achievements — 成果表
# =============================================================================
class Achievement(models.Model):
    achievement_id = models.CharField(max_length=20, primary_key=True, verbose_name='成果ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             db_column='user_id', to_field='user_id', verbose_name='用户')
    name = models.CharField(max_length=300, verbose_name='成果名称')
    type = models.CharField(max_length=30, blank=True, null=True, verbose_name='成果类型')
    year = models.IntegerField(blank=True, null=True, verbose_name='年份')
    level = models.CharField(max_length=20, blank=True, null=True, verbose_name='级别')

    class Meta:
        db_table = 'achievements'
        managed = True
        verbose_name = '成果'
        verbose_name_plural = '成果管理'

    def __str__(self):
        return self.name


# =============================================================================
# 12. download_resources — 下载资源表
# =============================================================================
class DownloadResource(models.Model):
    resource_id = models.CharField(max_length=20, primary_key=True, verbose_name='资源ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             db_column='user_id', to_field='user_id', verbose_name='上传者')
    resource_name = models.CharField(max_length=200, verbose_name='资源名称')
    type = models.CharField(max_length=50, blank=True, null=True, verbose_name='类型')
    file_path = models.CharField(max_length=500, verbose_name='文件路径')
    upload_date = models.DateTimeField(blank=True, null=True, verbose_name='上传日期')

    class Meta:
        db_table = 'download_resources'
        managed = True
        verbose_name = '下载资源'
        verbose_name_plural = '下载资源管理'

    def __str__(self):
        return self.resource_name


# =============================================================================
# 13. news — 新闻动态表
# =============================================================================
class News(models.Model):
    news_id = models.CharField(max_length=20, primary_key=True, verbose_name='新闻ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             db_column='user_id', to_field='user_id', verbose_name='发布者')
    title = models.CharField(max_length=200, verbose_name='标题')
    type = models.CharField(max_length=30, blank=True, null=True, verbose_name='类型')
    content = models.TextField(blank=True, null=True, verbose_name='内容')
    publish_date = models.DateTimeField(blank=True, null=True, verbose_name='发布日期')

    class Meta:
        db_table = 'news'
        managed = True
        verbose_name = '新闻'
        verbose_name_plural = '新闻管理'

    def __str__(self):
        return self.title
