"""Student management views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from ..models import Student
from ..forms import StudentForm


@login_required
def student_list(request):
    students = Student.objects.all().order_by('student_no')
    return render(request, 'management/student_list.html', {'students': students})


@login_required
def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            if not student.student_id:
                from ..models import gen_id
                student.student_id = gen_id('S')
            student.save()
            messages.success(request, f'学生 {student.name} 添加成功')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'management/student_form.html', {'form': form, 'title': '添加学生'})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f'学生 {student.name} 更新成功')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'management/student_form.html', {'form': form, 'title': '编辑学生'})


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    from ..models import Thesis
    theses = Thesis.objects.filter(student_no=student.student_no)
    return render(request, 'management/student_detail.html', {
        'student': student, 'theses': theses
    })


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        name = student.name
        student.delete()
        messages.success(request, f'学生 {name} 已删除')
        return redirect('student_list')
    return render(request, 'management/confirm_delete.html', {
        'object': student, 'title': '删除学生', 'back_url': 'student_list'
    })
