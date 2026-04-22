from django.db import models

# Create your models here.
# class Post(models.Model):
#     name = models.CharField(max_length= 50)
#     email = models.EmailField
#     password = models.TextField
class Batch(models.Model):
    name = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()
    fees = models.FloatField()

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Batch'
        verbose_name_plural =  'Batches'
        db_table = 'Batch' # custom table name

class Student(models.Model):
    username = models.CharField(max_length=100, null = False)
    fullname = models.CharField(max_length=100)
    age = models.IntegerField()
    rollno = models.IntegerField()
    email = models.EmailField(unique=True)
    address = models.TextField()
    password = models.CharField(max_length=100 )

    enroll_in = models.ForeignKey(Batch, on_delete=models.SET_NULL,null=True, blank=True)

    def __str__(self):
        return f"Student : {self.username}"
    

class StudentProfile(models.Model):
    profile_pic = models.ImageField(upload_to='avatars/', blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    user = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="profile", null=True)

    def __str__(self):
        return f"Profile of {self.user.username}"
    



class StudentThesis(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    submission_date = models.DateField()
    student = models.ForeignKey(Student, on_delete=models.CASCADE,related_name="thesis")

    def __str__(self):
        return f"thesis :{self.title} submit by {self.student.fullname}"
    

class Jobs(models.Model):

    CHOICES = (
        ('ONLINE', 'online'),
        ('OFFLINE', 'offline'),
    )
    title = models.CharField(max_length=100)
    experience_required_in_years = models.DecimalField(max_digits=2, decimal_places=1)
    duration_in_hours  = models.IntegerField()
    skill_required = models.TextField()
    mode = models.CharField(max_length=10, choices=CHOICES)
    salary = models.FloatField()

    student = models.ManyToManyField(Student)

    def __str__(self):
        return self.title



