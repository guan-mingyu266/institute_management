"""Download resource views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from ..models import DownloadResource
from ..forms import DownloadResourceForm


@login_required
def download_list(request):
    items = DownloadResource.objects.all().order_by('-upload_date')
    type_filter = request.GET.get('type', '')
    if type_filter:
        items = items.filter(type=type_filter)
    return render(request, 'management/download_list.html', {'items': items})


@login_required
def download_upload(request):
    if request.method == 'POST':
        form = DownloadResourceForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.resource_id:
                from ..models import gen_id
                item.resource_id = gen_id('DR')
            if not item.upload_date:
                item.upload_date = timezone.now()
            item.save()
            messages.success(request, '资源上传成功')
            return redirect('download_list')
    else:
        form = DownloadResourceForm(initial={'user': request.user})
    return render(request, 'management/download_form.html', {'form': form, 'title': '上传资源'})


@login_required
def download_edit(request, pk):
    item = get_object_or_404(DownloadResource, pk=pk)
    if request.method == 'POST':
        form = DownloadResourceForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '资源更新成功')
            return redirect('download_list')
    else:
        form = DownloadResourceForm(instance=item)
    return render(request, 'management/download_form.html', {'form': form, 'title': '编辑资源'})


@login_required
def download_delete(request, pk):
    item = get_object_or_404(DownloadResource, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '资源已删除')
        return redirect('download_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除资源', 'back_url': 'download_list'
    })
