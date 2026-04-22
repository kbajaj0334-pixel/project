from django.contrib import admin
from .models import Student, StudentProfile, StudentThesis, Batch, Jobs

# Register your models here.
admin.site.register(Student)
admin.site.register(StudentProfile)
admin.site.register(StudentThesis)
admin.site.register(Batch)
admin.site.register(Jobs)