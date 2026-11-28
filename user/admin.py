from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Courses, Student, StudentProfile, Teacher, TeacherProfile, User


class RoleUserAdmin(UserAdmin):
    """Uses Django's user admin so passwords are always stored hashed."""

    list_display = ("username", "email", "first_name", "last_name", "role")
    list_filter = ("role", "is_staff")
    fieldsets = UserAdmin.fieldsets + (("Role", {"fields": ("role",)}),)


class StudentAdmin(RoleUserAdmin):
    def get_queryset(self, request):
        return super().get_queryset(request).filter(role=User.Role.STUDENT)


class TeacherAdmin(RoleUserAdmin):
    def get_queryset(self, request):
        return super().get_queryset(request).filter(role=User.Role.TEACHER)


@admin.register(Courses)
class CoursesAdmin(admin.ModelAdmin):
    list_display = ("course_name", "teacher", "created_at")
    filter_horizontal = ("students",)


admin.site.register(User, RoleUserAdmin)
admin.site.register(Student, StudentAdmin)
admin.site.register(Teacher, TeacherAdmin)
admin.site.register(StudentProfile)
admin.site.register(TeacherProfile)
