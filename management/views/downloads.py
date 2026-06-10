"""Download zone management views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from ..models import DownloadCategory, DownloadFile
from ..forms import DownloadCategoryForm, DownloadFileForm


@login_required
def download_list(request):
    """Download file list — visible files based on user role"""
    user = request.user
    files = DownloadFile.objects.all().order_by('-upload_time')
    
    # Filter by permission level
    if user.role == '游客':
        files = files.filter(permission_level='公开')
    elif user.role == '学生':
        files = files.exclude(permission_level='管理员')
    elif user.role == '教师':
        files = files.exclude(permission_level='管理员')
    # Admin sees all
    
    cat = request.GET.get('category', '')
    if cat:
        files = files.filter(category_id=cat)
    
    categories = DownloadCategory.objects.all()
    return render(request, 'management/download_list.html', {
        'files': files, 'categories': categories
    })


@login_required
def download_upload(request):
    if request.method == 'POST':
        form = DownloadFileForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.file_id:
                from ..models import gen_id
                item.file_id = gen_id('DF')
            if not item.upload_user:
                item.upload_user = request.user
            if not item.upload_time:
                item.upload_time = timezone.now()
            item.save()
            messages.success(request, '文件上传成功')
            return redirect('download_list')
    else:
        form = DownloadFileForm(initial={'upload_user': request.user})
    return render(request, 'management/download_form.html', {'form': form, 'title': '上传文件'})


@login_required
def download_edit(request, pk):
    item = get_object_or_404(DownloadFile, pk=pk)
    if request.method == 'POST':
        form = DownloadFileForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '文件信息更新成功')
            return redirect('download_list')
    else:
        form = DownloadFileForm(instance=item)
    return render(request, 'management/download_form.html', {'form': form, 'title': '编辑文件'})


@login_required
def download_delete(request, pk):
    item = get_object_or_404(DownloadFile, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '文件已删除')
        return redirect('download_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除文件', 'back_url': 'download_list'
    })


# ---- Download Categories ----
@login_required
def download_category_list(request):
    items = DownloadCategory.objects.all().order_by('category_name')
    return render(request, 'management/download_category_list.html', {'items': items})


@login_required
def download_category_add(request):
    if request.method == 'POST':
        form = DownloadCategoryForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.category_id:
                from ..models import gen_id
                item.category_id = gen_id('DC')
            item.save()
            messages.success(request, '分类添加成功')
            return redirect('download_category_list')
    else:
        form = DownloadCategoryForm()
    return render(request, 'management/download_category_form.html', {'form': form, 'title': '添加分类'})


@login_required
def download_category_edit(request, pk):
    item = get_object_or_404(DownloadCategory, pk=pk)
    if request.method == 'POST':
        form = DownloadCategoryForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '分类更新成功')
            return redirect('download_category_list')
    else:
        form = DownloadCategoryForm(instance=item)
    return render(request, 'management/download_category_form.html', {'form': form, 'title': '编辑分类'})


@login_required
def download_category_delete(request, pk):
    item = get_object_or_404(DownloadCategory, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '分类已删除')
        return redirect('download_category_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除分类', 'back_url': 'download_category_list'
    })
