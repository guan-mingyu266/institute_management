"""Teacher management views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from ..models import Teacher
from ..forms import TeacherForm


@login_required
def teacher_list(request):
    teachers = Teacher.objects.all().order_by('job_no')
    return render(request, 'management/teacher_list.html', {'teachers': teachers})


@login_required
def teacher_add(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save(commit=False)
            if not teacher.teacher_id:
                from ..models import gen_id
                teacher.teacher_id = gen_id('T')
            teacher.save()
            messages.success(request, f'教师 {teacher.name} 添加成功')
            return redirect('teacher_list')
    else:
        form = TeacherForm()
    return render(request, 'management/teacher_form.html', {'form': form, 'title': '添加教师'})


@login_required
def teacher_edit(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, f'教师 {teacher.name} 更新成功')
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'management/teacher_form.html', {'form': form, 'title': '编辑教师'})


@login_required
def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    students = teacher.student_set.all() if hasattr(teacher, 'student_set') else []
    from ..models import TeachingAchievement
    achievements = TeachingAchievement.objects.filter(teacher=teacher)
    return render(request, 'management/teacher_detail.html', {
        'teacher': teacher, 'students': students, 'achievements': achievements
    })


@login_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        name = teacher.name
        teacher.delete()
        messages.success(request, f'教师 {name} 已删除')
        return redirect('teacher_list')
    return render(request, 'management/confirm_delete.html', {
        'object': teacher, 'title': '删除教师', 'back_url': 'teacher_list'
    })
