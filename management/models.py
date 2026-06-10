"""
网络攻防对抗技术研究所管理系统 — 数据模型
Database: openGauss (PostgreSQL compatible)
"""
import uuid
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone


def gen_id(prefix: str) -> str:
    """生成带前缀的短 UUID 主键"""
    return f"{prefix}{uuid.uuid4().hex[:12]}"


# =============================================================================
# 1. 用户与权限管理
# =============================================================================
class User(models.Model):
    """自定义用户模型 — 对应 users 表（非 AbstractUser，匹配现有表结构）"""
    user_id = models.CharField(max_length=20, primary_key=True, editable=False, verbose_name='用户ID')
    username = models.CharField(max_length=50, unique=True, verbose_name='用户名')
    password = models.CharField(max_length=255, db_column='password_hash', verbose_name='密码')
    role = models.CharField(max_length=20, default='学生',
                            choices=[
                                ('管理员', '管理员'), ('教师', '教师'),
                                ('学生', '学生'), ('游客', '游客')
                            ], verbose_name='角色')
    email = models.EmailField(max_length=100, blank=True, null=True, verbose_name='邮箱')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='手机号')
    avatar = models.CharField(max_length=500, blank=True, null=True, verbose_name='头像')
    status = models.CharField(max_length=20, default='正常', verbose_name='状态')
    last_login = models.DateTimeField(blank=True, null=True, verbose_name='最后登录')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='创建时间')

    # Django auth compatibility
    is_active = True
    is_anonymous = False
    is_authenticated = True
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['role']

    class Meta:
        db_table = 'users'
        verbose_name = '用户'
        verbose_name_plural = '用户管理'
        managed = False

    def save(self, *args, **kwargs):
        if not self.user_id:
            self.user_id = gen_id('U')
        super().save(*args, **kwargs)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    @property
    def is_superuser(self):
        return self.role == '管理员'

    def has_perm(self, perm, obj=None):
        return self.role == '管理员'

    def has_module_perms(self, app_label):
        return True

    def __str__(self):
        return f'{self.username} ({self.role})'


# =============================================================================
# 2. 人员管理
# =============================================================================
class Teacher(models.Model):
    """教师信息表"""
    teacher_id = models.CharField(max_length=20, primary_key=True, verbose_name='教师ID')
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True,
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
        verbose_name = '教师'
        verbose_name_plural = '教师管理'
        managed = False

    def __str__(self):
        return f'{self.name} ({self.job_no})'


class Student(models.Model):
    """学生信息表"""
    student_id = models.CharField(max_length=20, primary_key=True, verbose_name='学生ID')
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True,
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
        verbose_name = '学生'
        verbose_name_plural = '学生管理'
        managed = False

    def __str__(self):
        return f'{self.name} ({self.student_no})'


# =============================================================================
# 3. 项目与科研管理
# =============================================================================
class Project(models.Model):
    """项目信息表"""
    project_id = models.CharField(max_length=20, primary_key=True, verbose_name='项目ID')
    project_name = models.CharField(max_length=300, verbose_name='项目名称')
    leader_name = models.CharField(max_length=50, verbose_name='负责人姓名')

    class Meta:
        db_table = 'projects'
        verbose_name = '项目'
        verbose_name_plural = '项目管理'
        managed = False

    def __str__(self):
        return self.project_name


class ProjectMember(models.Model):
    """项目成员表"""
    member_id = models.CharField(max_length=20, primary_key=True, verbose_name='成员ID')
    project = models.ForeignKey(Project, on_delete=models.CASCADE,
                                db_column='project_id', to_field='project_id', verbose_name='项目')
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             db_column='user_id', to_field='user_id', verbose_name='用户')
    role_in_project = models.CharField(max_length=50, blank=True, null=True, verbose_name='项目角色')
    join_date = models.DateTimeField(blank=True, null=True, verbose_name='加入日期')

    class Meta:
        db_table = 'project_members'
        verbose_name = '项目成员'
        verbose_name_plural = '项目成员管理'
        managed = False

    def __str__(self):
        return f'{self.project.project_name} - {self.user.username}'


# =============================================================================
# 4. 成果管理
# =============================================================================
class Thesis(models.Model):
    """论文信息表"""
    thesis_id = models.CharField(max_length=20, primary_key=True, verbose_name='论文ID')
    student_no = models.CharField(max_length=20, verbose_name='学号')
    student_name = models.CharField(max_length=50, blank=True, null=True, verbose_name='学生姓名')
    thesis_title = models.CharField(max_length=500, verbose_name='论文题目')

    class Meta:
        db_table = 'theses'
        verbose_name = '论文'
        verbose_name_plural = '论文管理'
        managed = False

    def __str__(self):
        return self.thesis_title


class Patent(models.Model):
    """专利信息表"""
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
        verbose_name = '专利'
        verbose_name_plural = '专利管理'
        managed = False

    def __str__(self):
        return self.patent_name


class Textbook(models.Model):
    """教材信息表"""
    textbook_id = models.CharField(max_length=20, primary_key=True, verbose_name='教材ID')
    author = models.CharField(max_length=300, blank=True, null=True, verbose_name='作者')
    textbook_name = models.CharField(max_length=300, verbose_name='教材名称')
    isbn = models.CharField(max_length=30, blank=True, null=True, verbose_name='ISBN')
    publisher = models.CharField(max_length=200, blank=True, null=True, verbose_name='出版社')

    class Meta:
        db_table = 'textbooks'
        verbose_name = '教材'
        verbose_name_plural = '教材管理'
        managed = False

    def __str__(self):
        return self.textbook_name


class Course(models.Model):
    """课程信息表"""
    course_id = models.CharField(max_length=20, primary_key=True, verbose_name='课程ID')
    course_code = models.CharField(max_length=30, unique=True, verbose_name='课程编号')
    course_name = models.CharField(max_length=200, verbose_name='课程名称')
    course_nature = models.CharField(max_length=20, blank=True, null=True, verbose_name='课程性质')
    student_level = models.CharField(max_length=20, blank=True, null=True, verbose_name='学生层次')
    teaching_time = models.CharField(max_length=50, blank=True, null=True, verbose_name='授课时间')
    main_teacher = models.CharField(max_length=200, blank=True, null=True, verbose_name='主讲教师')

    class Meta:
        db_table = 'courses'
        verbose_name = '课程'
        verbose_name_plural = '课程管理'
        managed = False

    def __str__(self):
        return self.course_name


class TeachingAchievement(models.Model):
    """教学成果表"""
    achievement_id = models.CharField(max_length=20, primary_key=True, verbose_name='成果ID')
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True,
                               db_column='course_id', to_field='course_id', verbose_name='课程')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True,
                                db_column='teacher_id', to_field='teacher_id', verbose_name='教师')
    achievement_type = models.CharField(max_length=50, blank=True, null=True, verbose_name='成果类型')
    description = models.CharField(max_length=500, blank=True, null=True, verbose_name='描述')
    year = models.IntegerField(blank=True, null=True, verbose_name='年份')

    class Meta:
        db_table = 'teaching_achievements'
        verbose_name = '教学成果'
        verbose_name_plural = '教学成果管理'
        managed = False

    def __str__(self):
        return f'{self.achievement_type} - {self.description or ""}'


# =============================================================================
# 5. 网站内容管理
# =============================================================================
class WebsiteColumn(models.Model):
    """网站栏目表"""
    column_id = models.CharField(max_length=20, primary_key=True, verbose_name='栏目ID')
    column_name = models.CharField(max_length=100, verbose_name='栏目名称')
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True,
                               db_column='parent_id', to_field='column_id', verbose_name='父栏目')
    sort_order = models.IntegerField(default=0, verbose_name='排序')
    is_visible = models.CharField(max_length=10, default='是', verbose_name='是否可见')

    class Meta:
        db_table = 'website_columns'
        verbose_name = '网站栏目'
        verbose_name_plural = '网站栏目管理'
        managed = False

    def __str__(self):
        return self.column_name


class Article(models.Model):
    """文章表（新闻动态/通知公告/学术活动）"""
    article_id = models.CharField(max_length=20, primary_key=True, verbose_name='文章ID')
    column = models.ForeignKey(WebsiteColumn, on_delete=models.SET_NULL, null=True, blank=True,
                               db_column='column_id', to_field='column_id', verbose_name='所属栏目')
    title = models.CharField(max_length=300, verbose_name='标题')
    content = models.TextField(blank=True, null=True, verbose_name='内容')
    author = models.CharField(max_length=50, blank=True, null=True, verbose_name='作者')
    publish_date = models.DateTimeField(blank=True, null=True, verbose_name='发布日期')
    is_published = models.CharField(max_length=10, default='否', verbose_name='是否发布')
    clicks = models.IntegerField(default=0, verbose_name='点击量')

    class Meta:
        db_table = 'articles'
        verbose_name = '文章'
        verbose_name_plural = '网站内容管理'
        managed = False

    def __str__(self):
        return self.title


# =============================================================================
# 6. 图书借阅管理
# =============================================================================
class Book(models.Model):
    """图书信息表"""
    book_id = models.CharField(max_length=20, primary_key=True, verbose_name='图书ID')
    book_code = models.CharField(max_length=7, unique=True, verbose_name='图书编号')
    book_name = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=200, blank=True, null=True, verbose_name='作者')
    publish_year = models.IntegerField(blank=True, null=True, verbose_name='出版年份')
    status = models.CharField(max_length=20, default='在馆', verbose_name='状态')

    class Meta:
        db_table = 'books'
        verbose_name = '图书'
        verbose_name_plural = '图书管理'
        managed = False

    def __str__(self):
        return self.book_name


class BorrowRecord(models.Model):
    """借阅记录表"""
    borrow_id = models.CharField(max_length=20, primary_key=True, verbose_name='借阅ID')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                             db_column='user_id', to_field='user_id', verbose_name='借阅人')
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True, blank=True,
                             db_column='book_id', to_field='book_id', verbose_name='图书')
    borrow_date = models.DateTimeField(blank=True, null=True, verbose_name='借阅日期')
    due_date = models.DateTimeField(blank=True, null=True, verbose_name='应还日期')
    return_date = models.DateTimeField(blank=True, null=True, verbose_name='归还日期')
    status = models.CharField(max_length=20, default='待审核',
                              choices=[
                                  ('待审核', '待审核'), ('已批准', '已批准'),
                                  ('已拒绝', '已拒绝'), ('已归还', '已归还'),
                                  ('超期', '超期')
                              ], verbose_name='状态')
    book_code = models.CharField(max_length=20, blank=True, null=True, verbose_name='图书编号')
    borrower_name = models.CharField(max_length=50, blank=True, null=True, verbose_name='借阅人姓名')
    book_name = models.CharField(max_length=300, blank=True, null=True, verbose_name='书名')

    class Meta:
        db_table = 'borrow_records'
        verbose_name = '借阅记录'
        verbose_name_plural = '借阅记录管理'
        managed = False

    def __str__(self):
        return f'{self.borrower_name} - {self.book_name}'


# =============================================================================
# 7. 下载专区管理
# =============================================================================
class DownloadCategory(models.Model):
    """下载分类表"""
    category_id = models.CharField(max_length=20, primary_key=True, verbose_name='分类ID')
    category_name = models.CharField(max_length=100, verbose_name='分类名称')
    description = models.CharField(max_length=300, blank=True, null=True, verbose_name='描述')

    class Meta:
        db_table = 'download_categories'
        verbose_name = '下载分类'
        verbose_name_plural = '下载分类管理'
        managed = False

    def __str__(self):
        return self.category_name


class DownloadFile(models.Model):
    """下载文件表"""
    file_id = models.CharField(max_length=20, primary_key=True, verbose_name='文件ID')
    category = models.ForeignKey(DownloadCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                 db_column='category_id', to_field='category_id', verbose_name='分类')
    file_name = models.CharField(max_length=200, verbose_name='文件名')
    file_path = models.CharField(max_length=500, verbose_name='文件路径')
    file_size = models.BigIntegerField(blank=True, null=True, verbose_name='文件大小(字节)')
    upload_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                                    db_column='upload_user_id', to_field='user_id', verbose_name='上传者')
    upload_time = models.DateTimeField(blank=True, null=True, verbose_name='上传时间')
    download_count = models.IntegerField(default=0, verbose_name='下载次数')
    permission_level = models.CharField(max_length=20, default='公开',
                                         choices=[('公开', '公开'), ('登录', '登录用户'),
                                                  ('教师', '教师'), ('管理员', '管理员')],
                                         verbose_name='权限级别')

    class Meta:
        db_table = 'download_files'
        verbose_name = '下载文件'
        verbose_name_plural = '下载文件管理'
        managed = False

    def __str__(self):
        return self.file_name


# =============================================================================
# 8. 签到与行为统计
# =============================================================================
class SignInRecord(models.Model):
    """签到记录表"""
    record_id = models.CharField(max_length=20, primary_key=True, verbose_name='记录ID')
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             db_column='user_id', to_field='user_id', verbose_name='用户')
    sign_date = models.DateField(verbose_name='签到日期')
    sign_in_time = models.DateTimeField(blank=True, null=True, verbose_name='签到时间')
    sign_out_time = models.DateTimeField(blank=True, null=True, verbose_name='签出时间')

    class Meta:
        db_table = 'sign_in_records'
        verbose_name = '签到记录'
        verbose_name_plural = '签到记录管理'
        managed = False

    def __str__(self):
        return f'{self.user.username} - {self.sign_date}'
