"""Authentication views — custom session (no Django auth dependency)"""
from django.shortcuts import render, redirect
from django.contrib import messages
from ..forms import LoginForm
from ..models import User


def login_view(request):
    if request.session.get('_custom_user_id'):
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            try:
                user = User.objects.get(username=username, status='正常')
                if user.check_password(password):
                    request.session['_custom_user_id'] = user.user_id
                    request.session['_custom_username'] = user.username
                    request.session['_custom_role'] = user.role
                    messages.success(request, f'欢迎回来，{user.username}！')
                    return redirect('dashboard')
                else:
                    messages.error(request, '用户名或密码错误')
            except User.DoesNotExist:
                messages.error(request, '用户名或密码错误')
        else:
            messages.error(request, '用户名或密码错误')
    else:
        form = LoginForm()

    return render(request, 'management/login.html', {'form': form})


def logout_view(request):
    request.session.flush()
    messages.info(request, '已安全退出')
    return redirect('login')
