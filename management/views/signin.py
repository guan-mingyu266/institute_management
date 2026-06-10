"""Sign-in & statistics views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import timedelta
from django.utils import timezone
from ..models import SignInRecord
from ..forms import SignInRecordForm


@login_required
def signin_list(request):
    """签到记录列表"""
    records = SignInRecord.objects.all().order_by('-sign_date', '-sign_in_time')
    
    # Filter by date
    date_from = request.GET.get('from', '')
    date_to = request.GET.get('to', '')
    if date_from:
        records = records.filter(sign_date__gte=date_from)
    if date_to:
        records = records.filter(sign_date__lte=date_to)
    
    # Daily stats
    today = timezone.now().date()
    today_count = SignInRecord.objects.filter(sign_date=today).count()
    week_count = SignInRecord.objects.filter(
        sign_date__gte=today - timedelta(days=7)
    ).count()
    total_users = SignInRecord.objects.values('user').distinct().count()
    
    return render(request, 'management/signin_list.html', {
        'records': records,
        'today_count': today_count,
        'week_count': week_count,
        'total_users': total_users,
    })


@login_required
def signin_do(request):
    """签到/签出操作"""
    today = timezone.now().date()
    now = timezone.now()
    
    # Check if already signed in today
    existing = SignInRecord.objects.filter(
        user=request.user, sign_date=today
    ).first()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'sign_in':
            if existing:
                messages.warning(request, '今天已经签到过了')
            else:
                record = SignInRecord(
                    record_id=f'SI{timezone.now().strftime("%Y%m%d%H%M%S")}{request.user.pk}',
                    user=request.user,
                    sign_date=today,
                    sign_in_time=now,
                )
                record.save()
                messages.success(request, f'签到成功！{now.strftime("%H:%M:%S")}')
        
        elif action == 'sign_out':
            if existing and not existing.sign_out_time:
                existing.sign_out_time = now
                existing.save()
                duration = (now - existing.sign_in_time).total_seconds() / 3600
                messages.success(request, f'签出成功！本次在线 {duration:.1f} 小时')
            elif not existing:
                messages.error(request, '今天尚未签到')
            else:
                messages.warning(request, '今天已经签出过了')
        
        return redirect('signin_list')
    
    is_signed_in = existing and not existing.sign_out_time
    return render(request, 'management/signin_do.html', {
        'is_signed_in': is_signed_in,
        'today_signin': existing,
    })
