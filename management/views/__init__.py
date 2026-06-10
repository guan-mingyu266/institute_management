from .auth import login_view, logout_view
from .dashboard import dashboard
from .users import user_list, user_add, user_edit, user_delete
from .teachers import teacher_list, teacher_add, teacher_edit, teacher_detail, teacher_delete
from .students import student_list, student_add, student_edit, student_detail, student_delete
from .projects import project_list, project_add, project_edit, project_detail, project_delete
from .achievements import (
    thesis_list, thesis_add, thesis_edit, thesis_delete,
    patent_list, patent_add, patent_edit, patent_delete,
    textbook_list, textbook_add, textbook_edit, textbook_delete,
    course_list, course_add, course_edit, course_delete,
    achievement_list, achievement_add, achievement_edit, achievement_delete,
)
from .books import book_list, book_add, book_edit, book_delete, borrow_list, borrow_add, borrow_approve, borrow_reject, borrow_return, borrow_delete
from .content import news_list, news_add, news_edit, news_delete
from .downloads import download_list, download_upload, download_edit, download_delete
