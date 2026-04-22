from django.urls import path
from . import views

urlpatterns = [
    path('',    views.home, name= 'home'),
    path('about/',  views.about, name= 'about'),
    path('create/',  views.create_student, name= 'create_student'),
    path('data/',  views.show_student, name= 'show_student'),
    path('update/<int:id>',  views.update_student, name= 'update_student'),
    path('delete/<int:id>',  views.delete_student, name= 'delete_student'),

    path('profile/',  views.student_profile, name= 'student_profile'),
    path('login/', views.login, name='login'),
    path('signup/', views.register, name='signup'),
    path('home/', views.index, name='index'),
    path('logout/', views.logout, name='logout'),

    path('reset_password/', views.reset_password, name="reset_password")


]