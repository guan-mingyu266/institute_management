"""Dashboard"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from ..models import *


@login_required
def dashboard(request):
    stats = {
        'teacher_count': Teacher.objects.count(),
        'student_count': Student.objects.count(),
        'project_count': Project.objects.count(),
        'thesis_count': Thesis.objects.count(),
        'patent_count': Patent.objects.count(),
        'book_count': Book.objects.count(),
        'borrow_pending': BorrowRecord.objects.filter(status='待审核').count(),
        'news_count': News.objects.filter().count(),
        'download_count': DownloadResource.objects.count(),
    }
    recent_borrows = BorrowRecord.objects.all().order_by('-borrow_date')[:5]
    recent_news = News.objects.all().order_by('-publish_date')[:5]
    return render(request, 'management/dashboard.html', {
        'stats': stats,
        'recent_borrows': recent_borrows,
        'recent_news': recent_news,
    })
