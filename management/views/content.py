"""Website content management views (articles + columns)"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from ..models import Article, WebsiteColumn
from ..forms import ArticleForm, WebsiteColumnForm


# ---- Articles ----
@login_required
def article_list(request):
    items = Article.objects.all().order_by('-publish_date')
    col = request.GET.get('column', '')
    if col:
        items = items.filter(column_id=col)
    columns = WebsiteColumn.objects.all()
    return render(request, 'management/article_list.html', {
        'items': items, 'columns': columns
    })


@login_required
def article_add(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.article_id:
                from ..models import gen_id
                item.article_id = gen_id('AR')
            if not item.author:
                item.author = request.user.username
            item.save()
            messages.success(request, '文章发布成功')
            return redirect('article_list')
    else:
        form = ArticleForm()
    return render(request, 'management/article_form.html', {'form': form, 'title': '发布文章'})


@login_required
def article_edit(request, pk):
    item = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '文章更新成功')
            return redirect('article_list')
    else:
        form = ArticleForm(instance=item)
    return render(request, 'management/article_form.html', {'form': form, 'title': '编辑文章'})


@login_required
def article_delete(request, pk):
    item = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '文章已删除')
        return redirect('article_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除文章', 'back_url': 'article_list'
    })


# ---- Website Columns ----
@login_required
def column_list(request):
    items = WebsiteColumn.objects.all().order_by('sort_order')
    return render(request, 'management/column_list.html', {'items': items})


@login_required
def column_add(request):
    if request.method == 'POST':
        form = WebsiteColumnForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.column_id:
                from ..models import gen_id
                item.column_id = gen_id('CL')
            item.save()
            messages.success(request, '栏目添加成功')
            return redirect('column_list')
    else:
        form = WebsiteColumnForm()
    return render(request, 'management/column_form.html', {'form': form, 'title': '添加栏目'})


@login_required
def column_edit(request, pk):
    item = get_object_or_404(WebsiteColumn, pk=pk)
    if request.method == 'POST':
        form = WebsiteColumnForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '栏目更新成功')
            return redirect('column_list')
    else:
        form = WebsiteColumnForm(instance=item)
    return render(request, 'management/column_form.html', {'form': form, 'title': '编辑栏目'})


@login_required
def column_delete(request, pk):
    item = get_object_or_404(WebsiteColumn, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '栏目已删除')
        return redirect('column_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除栏目', 'back_url': 'column_list'
    })
