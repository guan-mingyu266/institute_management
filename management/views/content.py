"""News & content management views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from ..models import News
from ..forms import NewsForm


@login_required
def news_list(request):
    items = News.objects.all().order_by('-publish_date')
    type_filter = request.GET.get('type', '')
    if type_filter:
        items = items.filter(type=type_filter)
    return render(request, 'management/news_list.html', {'items': items})


@login_required
def news_add(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.news_id:
                from ..models import gen_id
                item.news_id = gen_id('NW')
            if not item.publish_date:
                item.publish_date = timezone.now()
            item.save()
            messages.success(request, '新闻发布成功')
            return redirect('news_list')
    else:
        form = NewsForm(initial={'user': request.user})
    return render(request, 'management/news_form.html', {'form': form, 'title': '发布新闻'})


@login_required
def news_edit(request, pk):
    item = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        form = NewsForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '新闻更新成功')
            return redirect('news_list')
    else:
        form = NewsForm(instance=item)
    return render(request, 'management/news_form.html', {'form': form, 'title': '编辑新闻'})


@login_required
def news_delete(request, pk):
    item = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '新闻已删除')
        return redirect('news_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除新闻', 'back_url': 'news_list'
    })
