"""Project management views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from ..models import Project, ProjectMember
from ..forms import ProjectForm, ProjectMemberForm


@login_required
def project_list(request):
    projects = Project.objects.all().order_by('-project_id')
    return render(request, 'management/project_list.html', {'projects': projects})


@login_required
def project_add(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            if not project.project_id:
                from ..models import gen_id
                project.project_id = gen_id('PJ')
            project.save()
            messages.success(request, f'项目 {project.project_name} 创建成功')
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'management/project_form.html', {'form': form, 'title': '添加项目'})


@login_required
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, f'项目 {project.project_name} 更新成功')
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'management/project_form.html', {'form': form, 'title': '编辑项目'})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    members = ProjectMember.objects.filter(project=project)
    return render(request, 'management/project_detail.html', {
        'project': project, 'members': members
    })


@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        name = project.project_name
        project.delete()
        messages.success(request, f'项目 {name} 已删除')
        return redirect('project_list')
    return render(request, 'management/confirm_delete.html', {
        'object': project, 'title': '删除项目', 'back_url': 'project_list'
    })


# Project Members
@login_required
def project_member_add(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if request.method == 'POST':
        form = ProjectMemberForm(request.POST)
        if form.is_valid():
            member = form.save(commit=False)
            if not member.member_id:
                from ..models import gen_id
                member.member_id = gen_id('PM')
            member.project = project
            member.save()
            messages.success(request, '项目成员添加成功')
            return redirect('project_detail', pk=project_id)
    else:
        form = ProjectMemberForm(initial={'project': project})
    return render(request, 'management/project_member_form.html', {
        'form': form, 'project': project, 'title': '添加项目成员'
    })


@login_required
def project_member_delete(request, project_id, pk):
    member = get_object_or_404(ProjectMember, pk=pk)
    if request.method == 'POST':
        member.delete()
        messages.success(request, '项目成员已移除')
        return redirect('project_detail', pk=project_id)
    return render(request, 'management/confirm_delete.html', {
        'object': member, 'title': '移除项目成员', 'back_url': 'project_detail',
        'back_pk': project_id
    })
