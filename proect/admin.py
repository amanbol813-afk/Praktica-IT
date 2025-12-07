from django.contrib import admin
from .models import (
    Post,
    Certificate,
    Student,
    Category,
    Category_r,
    Rabota,
    StudyRequest,
    JobRequest,
    ContactInfo
)


admin.site.register(Category)
admin.site.register(Post)
admin.site.register(Certificate)
admin.site.register(Student)
admin.site.register(Category_r)
admin.site.register(Rabota)
admin.site.register(StudyRequest)
admin.site.register(JobRequest)
admin.site.register(ContactInfo)
