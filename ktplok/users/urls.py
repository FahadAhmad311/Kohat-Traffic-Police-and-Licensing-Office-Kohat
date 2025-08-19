from django.urls import path
from .views import (
    HomeView,
    StudentSignInView, TrainerSignInView, AdminSignInView,
    StudentSignUpView, TrainerSignUpView, AdminSignUpView,
    student_signup, trainer_signup, admin_signup,
    student_signin, trainer_signin, admin_signin,
    student_dashboard, trainer_dashboard, admin_dashboard,
    logout_view,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('signin/student/', student_signin, name='signin_student'),
    path('signin/trainer/', trainer_signin, name='signin_trainer'),
    path('signin/admin/', admin_signin, name='signin_admin'),
    path('signup/student/', student_signup, name='signup_student'),
    path('signup/trainer/', trainer_signup, name='signup_trainer'),
    path('signup/admin/', admin_signup, name='signup_admin'),
    path('dashboard/student/', student_dashboard, name='student_dashboard'),
    path('dashboard/trainer/', trainer_dashboard, name='trainer_dashboard'),
    path('dashboard/admin/', admin_dashboard, name='admin_dashboard'),
    path('logout/', logout_view, name='logout'),
] 