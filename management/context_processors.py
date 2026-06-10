"""Context processors for global template variables"""
from management.models import User


def navigation(request):
    """提供全局导航菜单数据"""
    menus = [
        {'label': '仪表盘', 'icon': 'bi-speedometer2', 'url': 'dashboard', 'roles': ['管理员', '教师', '学生', '游客']},
        {'label': '用户管理', 'icon': 'bi-people', 'url': 'user_list', 'roles': ['管理员']},
        {'label': '教师管理', 'icon': 'bi-person-badge', 'url': 'teacher_list', 'roles': ['管理员', '教师']},
        {'label': '学生管理', 'icon': 'bi-person-lines-fill', 'url': 'student_list', 'roles': ['管理员', '教师']},
        {'label': '项目管理', 'icon': 'bi-folder', 'url': 'project_list', 'roles': ['管理员', '教师', '学生']},
        {'label': '论文管理', 'icon': 'bi-file-earmark-text', 'url': 'thesis_list', 'roles': ['管理员', '教师', '学生']},
        {'label': '专利管理', 'icon': 'bi-shield-check', 'url': 'patent_list', 'roles': ['管理员', '教师', '学生']},
        {'label': '教材管理', 'icon': 'bi-book', 'url': 'textbook_list', 'roles': ['管理员', '教师']},
        {'label': '课程管理', 'icon': 'bi-mortarboard', 'url': 'course_list', 'roles': ['管理员', '教师']},
        {'label': '教学成果', 'icon': 'bi-trophy', 'url': 'achievement_list', 'roles': ['管理员', '教师']},
        {'label': '图书管理', 'icon': 'bi-journal', 'url': 'book_list', 'roles': ['管理员', '教师', '学生']},
        {'label': '借阅记录', 'icon': 'bi-arrow-left-right', 'url': 'borrow_list', 'roles': ['管理员', '教师', '学生']},
        {'label': '网站内容', 'icon': 'bi-newspaper', 'url': 'article_list', 'roles': ['管理员']},
        {'label': '下载专区', 'icon': 'bi-download', 'url': 'download_list', 'roles': ['管理员', '教师', '学生']},
        {'label': '签到统计', 'icon': 'bi-calendar-check', 'url': 'signin_list', 'roles': ['管理员', '教师', '学生']},
    ]
    
    user_role = None
    if request.user.is_authenticated:
        try:
            user_role = request.user.role
        except Exception:
            user_role = None
    
    return {
        'navigation_menus': menus,
        'user_role': user_role,
    }
