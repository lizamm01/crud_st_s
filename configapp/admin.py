from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Student, Teacher

class UserAdmin(BaseUserAdmin):
    list_display = ("id", "phone_number", "email", "is_admin", "is_teacher", "is_student", "is_active")
    list_filter = ("is_admin", "is_teacher", "is_student", "is_active")
    search_fields = ("phone_number", "email")
    ordering = ("id",)
    fieldsets = (
        (None, {"fields": ("phone_number", "email", "password")}),
        ("Permissions", {"fields": ("is_admin", "is_teacher", "is_student", "is_active", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("phone_number", "email", "password1", "password2", "is_admin", "is_teacher", "is_student", "is_active"),
        }),
    )

class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "faculty", "group")
    search_fields = ("user__phone_number", "faculty", "group")

class TeacherAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "subject", "experience")
    search_fields = ("user__phone_number", "subject")

admin.site.register(User, UserAdmin)
admin.site.register(Student, StudentAdmin)
admin.site.register(Teacher, TeacherAdmin)
