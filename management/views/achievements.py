"""Achievement management views (thesis, patent, textbook, course, teaching)"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from ..models import Thesis, Patent, Textbook, Course, TeachingAchievement
from ..forms import (ThesisForm, PatentForm, TextbookForm, CourseForm, TeachingAchievementForm)


# ---- Thesis ----
@login_required
def thesis_list(request):
    items = Thesis.objects.all().order_by('-thesis_id')
    return render(request, 'management/thesis_list.html', {'items': items})


@login_required
def thesis_add(request):
    if request.method == 'POST':
        form = ThesisForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.thesis_id:
                from ..models import gen_id
                item.thesis_id = gen_id('TH')
            item.save()
            messages.success(request, '论文添加成功')
            return redirect('thesis_list')
    else:
        form = ThesisForm()
    return render(request, 'management/thesis_form.html', {'form': form, 'title': '添加论文'})


@login_required
def thesis_edit(request, pk):
    item = get_object_or_404(Thesis, pk=pk)
    if request.method == 'POST':
        form = ThesisForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '论文更新成功')
            return redirect('thesis_list')
    else:
        form = ThesisForm(instance=item)
    return render(request, 'management/thesis_form.html', {'form': form, 'title': '编辑论文'})


@login_required
def thesis_delete(request, pk):
    item = get_object_or_404(Thesis, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '论文已删除')
        return redirect('thesis_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除论文', 'back_url': 'thesis_list'
    })


# ---- Patent ----
@login_required
def patent_list(request):
    items = Patent.objects.all().order_by('-application_date')
    return render(request, 'management/patent_list.html', {'items': items})


@login_required
def patent_add(request):
    if request.method == 'POST':
        form = PatentForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.patent_id:
                from ..models import gen_id
                item.patent_id = gen_id('PT')
            item.save()
            messages.success(request, '专利添加成功')
            return redirect('patent_list')
    else:
        form = PatentForm()
    return render(request, 'management/patent_form.html', {'form': form, 'title': '添加专利'})


@login_required
def patent_edit(request, pk):
    item = get_object_or_404(Patent, pk=pk)
    if request.method == 'POST':
        form = PatentForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '专利更新成功')
            return redirect('patent_list')
    else:
        form = PatentForm(instance=item)
    return render(request, 'management/patent_form.html', {'form': form, 'title': '编辑专利'})


@login_required
def patent_delete(request, pk):
    item = get_object_or_404(Patent, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '专利已删除')
        return redirect('patent_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除专利', 'back_url': 'patent_list'
    })


# ---- Textbook ----
@login_required
def textbook_list(request):
    items = Textbook.objects.all().order_by('textbook_name')
    return render(request, 'management/textbook_list.html', {'items': items})


@login_required
def textbook_add(request):
    if request.method == 'POST':
        form = TextbookForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.textbook_id:
                from ..models import gen_id
                item.textbook_id = gen_id('TB')
            item.save()
            messages.success(request, '教材添加成功')
            return redirect('textbook_list')
    else:
        form = TextbookForm()
    return render(request, 'management/textbook_form.html', {'form': form, 'title': '添加教材'})


@login_required
def textbook_edit(request, pk):
    item = get_object_or_404(Textbook, pk=pk)
    if request.method == 'POST':
        form = TextbookForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '教材更新成功')
            return redirect('textbook_list')
    else:
        form = TextbookForm(instance=item)
    return render(request, 'management/textbook_form.html', {'form': form, 'title': '编辑教材'})


@login_required
def textbook_delete(request, pk):
    item = get_object_or_404(Textbook, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '教材已删除')
        return redirect('textbook_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除教材', 'back_url': 'textbook_list'
    })


# ---- Course ----
@login_required
def course_list(request):
    items = Course.objects.all().order_by('course_code')
    return render(request, 'management/course_list.html', {'items': items})


@login_required
def course_add(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.course_id:
                from ..models import gen_id
                item.course_id = gen_id('CS')
            item.save()
            messages.success(request, '课程添加成功')
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'management/course_form.html', {'form': form, 'title': '添加课程'})


@login_required
def course_edit(request, pk):
    item = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '课程更新成功')
            return redirect('course_list')
    else:
        form = CourseForm(instance=item)
    return render(request, 'management/course_form.html', {'form': form, 'title': '编辑课程'})


@login_required
def course_delete(request, pk):
    item = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '课程已删除')
        return redirect('course_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除课程', 'back_url': 'course_list'
    })


# ---- Teaching Achievement ----
@login_required
def achievement_list(request):
    items = TeachingAchievement.objects.all().order_by('-year')
    return render(request, 'management/achievement_list.html', {'items': items})


@login_required
def achievement_add(request):
    if request.method == 'POST':
        form = TeachingAchievementForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if not item.achievement_id:
                from ..models import gen_id
                item.achievement_id = gen_id('TA')
            item.save()
            messages.success(request, '教学成果添加成功')
            return redirect('achievement_list')
    else:
        form = TeachingAchievementForm()
    return render(request, 'management/achievement_form.html', {'form': form, 'title': '添加教学成果'})


@login_required
def achievement_edit(request, pk):
    item = get_object_or_404(TeachingAchievement, pk=pk)
    if request.method == 'POST':
        form = TeachingAchievementForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, '教学成果更新成功')
            return redirect('achievement_list')
    else:
        form = TeachingAchievementForm(instance=item)
    return render(request, 'management/achievement_form.html', {'form': form, 'title': '编辑教学成果'})


@login_required
def achievement_delete(request, pk):
    item = get_object_or_404(TeachingAchievement, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, '教学成果已删除')
        return redirect('achievement_list')
    return render(request, 'management/confirm_delete.html', {
        'object': item, 'title': '删除教学成果', 'back_url': 'achievement_list'
    })
