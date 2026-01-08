from django.contrib import admin
from .models import Todo, Course, Lesson, Enrollment, Review

# تسجيل كل الموديلات في الـ admin
admin.site.register(Todo)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Enrollment)
admin.site.register(Review)
