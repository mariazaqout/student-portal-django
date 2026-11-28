from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic.edit import UpdateView

from .forms import LoginForm
from .models import Courses, StudentProfile, TeacherProfile, User


def has_role(role):
    return lambda user: user.is_authenticated and user.role == role


student_required = user_passes_test(has_role(User.Role.STUDENT), login_url="student_login")
teacher_required = user_passes_test(has_role(User.Role.TEACHER), login_url="teacher_login")


def _login(request, role, template, success_url):
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request, username=form.cleaned_data["username"], password=form.cleaned_data["password"]
        )
        if user is not None and user.role == role:
            login(request, user)
            return redirect(success_url)
        return render(request, template, {"alert": True, "form": form})
    return render(request, template, {"form": form})


# ---------- Students ----------


def student_login(request):
    return _login(request, User.Role.STUDENT, "user/student/student_login.html", "student_profile")


@student_required
def student_profile(request):
    StudentProfile.objects.get_or_create(user=request.user)
    return render(request, "user/student/student_profile.html")


@method_decorator(student_required, name="dispatch")
class StudentProfileUpdateView(UpdateView):
    model = StudentProfile
    fields = [
        "full_name",
        "student_id",
        "address",
        "image",
        "phone",
        "university",
        "major",
        "date_of_birth",
        "gender",
    ]
    template_name = "user/student/studentprofile_update_form.html"
    success_url = reverse_lazy("student_profile")

    def get_object(self, queryset=None):
        # Students can only edit their own profile.
        return get_object_or_404(StudentProfile, user=self.request.user)


@student_required
def student_courses(request):
    courses = request.user.courses.select_related("teacher__teacherprofile")
    return render(request, "user/StudentCourses.html", {"courses": courses})


# ---------- Teachers ----------


def teacher_login(request):
    return _login(request, User.Role.TEACHER, "user/teacher/teacher_login.html", "teacher_profile")


@teacher_required
def teacher_profile(request):
    TeacherProfile.objects.get_or_create(user=request.user)
    return render(request, "user/teacher/teacher_profile.html")


@method_decorator(teacher_required, name="dispatch")
class TeacherProfileUpdateView(UpdateView):
    model = TeacherProfile
    fields = ["full_name", "teacher_id", "image", "phone", "university", "major"]
    template_name = "user/teacher/teacherprofile_update_form.html"
    success_url = reverse_lazy("teacher_profile")

    def get_object(self, queryset=None):
        return get_object_or_404(TeacherProfile, user=self.request.user)


@teacher_required
def teacher_courses(request):
    courses = request.user.teaching_courses.prefetch_related("students__studentprofile")
    return render(request, "user/teacher/teacher_courses.html", {"courses": courses})


# ---------- Shared ----------


def Logout(request):
    role = getattr(request.user, "role", None)
    logout(request)
    return redirect("teacher_login" if role == User.Role.TEACHER else "student_login")


def change_password(request):
    if not request.user.is_authenticated:
        return redirect("student_login")
    base = (
        "user/teacher/teacher_navbar.html"
        if request.user.role == User.Role.TEACHER
        else "user/student/student_navbar.html"
    )
    context = {"base_template": base}
    if request.method == "POST":
        user = request.user
        if user.check_password(request.POST.get("current_password", "")):
            user.set_password(request.POST["new_password"])
            user.save()
            update_session_auth_hash(request, user)
            context["alert"] = True
        else:
            context["currpasswrong"] = True
    return render(request, "user/change_password.html", context)
