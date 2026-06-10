"""Book & borrow management views"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from ..models import Book, BorrowRecord
from ..forms import BookForm, BorrowRecordForm


# ---- Book ----
@login_required
def book_list(request):
    status = request.GET.get('status', '')
    q = request.GET.get('q', '')
    books = Book.objects.all().order_by('book_code')
    if status:
        books = books.filter(status=status)
    if q:
        books = books.filter(book_name__icontains=q) | books.filter(author__icontains=q)
    return render(request, 'management/book_list.html', {'books': books})


@login_required
def book_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            if not book.book_id:
                from ..models import gen_id
                book.book_id = gen_id('BK')
            book.save()
            messages.success(request, f'图书 {book.book_name} 添加成功')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'management/book_form.html', {'form': form, 'title': '添加图书'})


@login_required
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, f'图书 {book.book_name} 更新成功')
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'management/book_form.html', {'form': form, 'title': '编辑图书'})


@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        name = book.book_name
        book.delete()
        messages.success(request, f'图书 {name} 已删除')
        return redirect('book_list')
    return render(request, 'management/confirm_delete.html', {
        'object': book, 'title': '删除图书', 'back_url': 'book_list'
    })


# ---- Borrow Record ----
@login_required
def borrow_list(request):
    status_filter = request.GET.get('status', '')
    records = BorrowRecord.objects.all().order_by('-borrow_date')
    if status_filter:
        records = records.filter(status=status_filter)
    return render(request, 'management/borrow_list.html', {'records': records})


@login_required
def borrow_add(request):
    if request.method == 'POST':
        form = BorrowRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            if not record.borrow_id:
                from ..models import gen_id
                record.borrow_id = gen_id('BR')
            record.save()
            # Update book status
            if record.status == '已批准':
                try:
                    book = Book.objects.get(pk=record.book_id)
                    book.status = '借出'
                    book.save()
                except Book.DoesNotExist:
                    pass
            messages.success(request, '借阅申请已提交')
            return redirect('borrow_list')
    else:
        initial = {}
        if request.user.role in ('教师', '学生'):
            initial['borrower_name'] = request.user.username
        form = BorrowRecordForm(initial=initial)
    return render(request, 'management/borrow_form.html', {'form': form, 'title': '申请借阅'})


@login_required
def borrow_approve(request, pk):
    record = get_object_or_404(BorrowRecord, pk=pk)
    if record.status == '待审核':
        record.status = '已批准'
        record.save()
        try:
            book = Book.objects.get(pk=record.book_id)
            book.status = '借出'
            book.save()
        except Book.DoesNotExist:
            pass
        messages.success(request, f'借阅申请已批准')
    return redirect('borrow_list')


@login_required
def borrow_reject(request, pk):
    record = get_object_or_404(BorrowRecord, pk=pk)
    if record.status == '待审核':
        record.status = '已拒绝'
        record.save()
        messages.info(request, f'借阅申请已拒绝')
    return redirect('borrow_list')


@login_required
def borrow_return(request, pk):
    record = get_object_or_404(BorrowRecord, pk=pk)
    if record.status in ('已批准', '超期'):
        record.status = '已归还'
        record.return_date = timezone.now()
        record.save()
        try:
            book = Book.objects.get(pk=record.book_id)
            book.status = '在馆'
            book.save()
        except Book.DoesNotExist:
            pass
        messages.success(request, f'图书已归还')
    return redirect('borrow_list')


@login_required
def borrow_delete(request, pk):
    record = get_object_or_404(BorrowRecord, pk=pk)
    if request.method == 'POST':
        record.delete()
        messages.success(request, '借阅记录已删除')
        return redirect('borrow_list')
    return render(request, 'management/confirm_delete.html', {
        'object': record, 'title': '删除借阅记录', 'back_url': 'borrow_list'
    })
