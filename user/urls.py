from django.urls import path

from . import views

urlpatterns = [
    path("student_login/", views.student_login, name="student_login"),
    path("student_profile/", views.student_profile, name="student_profile"),
    path("update_student_profile/", views.StudentProfileUpdateView.as_view(), name="update_student_profile"),
    path("student_courses/", views.student_courses, name="student_courses"),
    path("teacher_login/", views.teacher_login, name="teacher_login"),
    path("teacher_profile/", views.teacher_profile, name="teacher_profile"),
    path("update_teacher_profile/", views.TeacherProfileUpdateView.as_view(), name="update_teacher_profile"),
    path("teacher_courses/", views.teacher_courses, name="teacher_courses"),
    path("logout/", views.Logout, name="logout"),
    path("change_password/", views.change_password, name="change_password"),
]
