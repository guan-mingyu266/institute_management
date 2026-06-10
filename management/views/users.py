"""User management views (admin only)"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from ..models import User
from ..forms import UserForm


def admin_required(view_func):
    """Decorator: only admin"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.role != '管理员':
            messages.error(request, '权限不足，需要管理员权限')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@admin_required
def user_list(request):
    users = User.objects.all().order_by('-created_at')
    return render(request, 'management/user_list.html', {'users': users})


@login_required
@admin_required
def user_add(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data.get('password')
            if password:
                user.set_password(password)
            user.save()
            messages.success(request, f'用户 {user.username} 创建成功')
            return redirect('user_list')
    else:
        form = UserForm()
    return render(request, 'management/user_form.html', {'form': form, 'title': '添加用户'})


@login_required
@admin_required
def user_edit(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            u = form.save(commit=False)
            password = form.cleaned_data.get('password')
            if password:
                u.set_password(password)
            u.save()
            messages.success(request, f'用户 {user.username} 更新成功')
            return redirect('user_list')
    else:
        form = UserForm(instance=user)
    return render(request, 'management/user_form.html', {'form': form, 'title': '编辑用户'})


@login_required
@admin_required
def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f'用户 {username} 已删除')
        return redirect('user_list')
    return render(request, 'management/confirm_delete.html', {
        'object': user, 'title': '删除用户', 'back_url': 'user_list'
    })
