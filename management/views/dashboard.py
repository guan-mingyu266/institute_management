"""Dashboard views"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from ..models import *


@login_required
def dashboard(request):
    """系统仪表盘"""
    user = request.user
    
    # 各模块统计
    stats = {
        'teacher_count': Teacher.objects.count(),
        'student_count': Student.objects.count(),
        'project_count': Project.objects.count(),
        'thesis_count': Thesis.objects.count(),
        'patent_count': Patent.objects.count(),
        'book_count': Book.objects.count(),
        'borrow_pending': BorrowRecord.objects.filter(status='待审核').count(),
        'article_count': Article.objects.filter(is_published='是').count(),
        'download_count': DownloadFile.objects.count(),
    }
    
    # 最近的借阅记录
    recent_borrows = BorrowRecord.objects.all().order_by('-borrow_date')[:5]
    
    # 最近的签到
    recent_signins = SignInRecord.objects.all().order_by('-sign_date')[:5]
    
    # 最近的文章
    recent_articles = Article.objects.filter(is_published='是').order_by('-publish_date')[:5]
    
    context = {
        'stats': stats,
        'recent_borrows': recent_borrows,
        'recent_signins': recent_signins,
        'recent_articles': recent_articles,
    }
    return render(request, 'management/dashboard.html', context)
