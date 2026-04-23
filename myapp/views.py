from django.shortcuts import render, HttpResponse, get_object_or_404, redirect
from .models import Student, StudentProfile
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
# Create your views here.
from django.contrib import messages
import random
import string

def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def create_student(request):
    if request.method == "POST":
        username =   request.POST.get("username")
        fullname =   request.POST.get("fullname")
        email =      request.POST.get("email")
        rollno =     request.POST.get("rollno")
        age =        request.POST.get("age")
        address =    request.POST.get("address")
 
        Student.objects.create(
            username = username,
            fullname =fullname,
            email =   email,
            rollno = rollno, 
            age =     age,
            address = address
        )
        print("student data added successfully")

    return render(request, "create_student.html")

def show_student(request):
    students =  Student.objects.all()

    context = {
        "student_data":students
    }
    return render(request, "show_student.html", context)

def update_student(request, id):
    # student =  Student.objects.get(id =id)
    student =  get_object_or_404(Student, id =id )
  
    if request.method == "POST":
        student.username =   request.POST.get("username")
        student.fullname =   request.POST.get("fullname")
        student.email =      request.POST.get("email")
        student.rollno =     request.POST.get("rollno")
        student.age =        request.POST.get("age")
        student.address =    request.POST.get("address")

        student.save()
        return redirect('show_student')
    return render(request, "update_student.html",  {"student": student} )

def delete_student(request, id):
    student =  get_object_or_404(Student, id =id )
    if request.method == "POST":
        student.delete()
        return redirect("show_student")
    return render(request, "delete_student.html", {"student":student})

def student_profile(request):

    if request.method == "POST":
        username =  request.POST.get("username")
        avatar =    request.FILES.get("avatar") 
        resume =    request.FILES.get("resume")

        StudentProfile.objects.create(
            username = username,
            profile_pic =  avatar,
            resume =  resume
        )

    students = StudentProfile.objects.all()
    context = {
        "student_data":students
    }

    return render(request, "student_profile.html", context)




def login(request):
    if request.method == "POST":
        form_email     =   request.POST.get("email")
        password  = request.POST.get("password")
        try:
            student =  Student.objects.get(email = form_email )
            if check_password(password, student.password):
                print(student.username)
                request.session["user"] = student.username
                request.session["email"] = student.email
                return redirect('index')
            else:
                messages.error(request, "Invalid Password")
                return redirect('login')
        except:
           
            messages.error(request, "Student with this email does not exist")
            return redirect('login')


    return render(request, "login.html")



def register(request):
    if request.method == "POST":
        username =   request.POST.get("username")
        fullname =   request.POST.get("fullname")
        email =      request.POST.get("email")
        rollno =     request.POST.get("rollno")
        age =        request.POST.get("age")
        address =    request.POST.get("address")
        password =   request.POST.get("password")
 
        Student.objects.create(
            username = username,
            fullname =fullname,
            email =   email,
            rollno = rollno, 
            age =     age,
            address = address,
            password= make_password(password)
        )
        print("student data added successfully")
        return redirect('login')
    return render(request, "register.html")

def index(request):
    if not request.session.get("user"):
        return redirect('login')
    email = request.session.get('email')
    student = Student.objects.get(email= email)

    context = {
        "student_detail" : student
    }
    return render(request, "index.html", context)

def logout(request):
    request.session.flush()

    return redirect('login')

def reset_password(request):
    if request.method=="POST":
        email = request.POST.get('email')
        try:
            student = Student.objects.get(email = email)

            characters = string.ascii_letters+string.digits
            new_password=""
            for i in range(1,9):
                new_password += "".join(random.choices(characters))

            student.password = make_password(new_password)
            student.save()
            send_mail(
                'New Password',
                f'Your new password is {new_password}',
                'kbajaj0334@gmail.com',
                [email]
            )
        except:
            print("invalid mail")
            
    return redirect('login')