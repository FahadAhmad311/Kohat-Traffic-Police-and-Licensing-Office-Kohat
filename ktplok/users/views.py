from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.contrib.auth.models import User
from django.contrib import messages
from courseapp.models import Course
from users.models import StudentProfile
from users.models import TrainerProfile
from users.models import AdminProfile
from licensing.models import Enrollment
from django.core.files.storage import default_storage
from django.db import transaction
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

# Decorators to restrict access to each role
def student_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not hasattr(request.user, 'studentprofile'):
            messages.error(request, 'Access denied.')
            return redirect('signin_student')
        return view_func(request, *args, **kwargs)
    return login_required(_wrapped_view)

def trainer_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not hasattr(request.user, 'trainerprofile'):
            messages.error(request, 'Access denied.')
            return redirect('signin_trainer')
        return view_func(request, *args, **kwargs)
    return login_required(_wrapped_view)

def admin_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not hasattr(request.user, 'adminprofile'):
            messages.error(request, 'Access denied.')
            return redirect('signin_admin')
        return view_func(request, *args, **kwargs)
    return login_required(_wrapped_view)

# Create your views here.

class HomeView(TemplateView):
    template_name = 'home.html'

class StudentSignInView(TemplateView):
    template_name = 'signin_student.html'

class TrainerSignInView(TemplateView):
    template_name = 'signin_trainer.html'

class AdminSignInView(TemplateView):
    template_name = 'signin_admin.html'

class StudentSignUpView(TemplateView):
    template_name = 'signup_student.html'

class TrainerSignUpView(TemplateView):
    template_name = 'signup_trainer.html'

class AdminSignUpView(TemplateView):
    template_name = 'signup_admin.html'

def student_signup(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        age = request.POST.get('age')
        course_id = request.POST.get('course')
        student_pic = request.FILES.get('student_pic')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'signup_student.html', {'courses': courses})
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'signup_student.html', {'courses': courses})
        try:
            with transaction.atomic():
                user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
                profile = StudentProfile.objects.create(user=user, age=age, student_pic=student_pic)
                course = Course.objects.get(id=course_id)
                Enrollment.objects.create(student=profile, course=course)
            messages.success(request, 'Registration successful! Please sign in.')
            return redirect('signin_student')
        except Exception as e:
            messages.error(request, f'Error: {e}')
            return render(request, 'signup_student.html', {'courses': courses})
    return render(request, 'signup_student.html', {'courses': courses})

def trainer_signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        designation = request.POST.get('designation')
        trainer_picture = request.FILES.get('trainer_picture')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'signup_trainer.html')
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'signup_trainer.html')
        try:
            with transaction.atomic():
                user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
                TrainerProfile.objects.create(user=user, designation=designation, trainer_picture=trainer_picture)
            messages.success(request, 'Registration successful! Please sign in.')
            return redirect('signin_trainer')
        except Exception as e:
            messages.error(request, f'Error: {e}')
            return render(request, 'signup_trainer.html')
    return render(request, 'signup_trainer.html')

def admin_signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'signup_admin.html')
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'signup_admin.html')
        try:
            with transaction.atomic():
                user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
                AdminProfile.objects.create(user=user)
            messages.success(request, 'Registration successful! Please sign in.')
            return redirect('signin_admin')
        except Exception as e:
            messages.error(request, f'Error: {e}')
            return render(request, 'signup_admin.html')
    return render(request, 'signup_admin.html')

def student_signin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            try:
                user.studentprofile
            except StudentProfile.DoesNotExist:
                messages.error(request, 'No student profile found for this account.')
                return render(request, 'signin_student.html')
            login(request, user)
            return redirect('student_dashboard')
        else:
            messages.error(request, 'Invalid email or password.')
            return render(request, 'signin_student.html')
    return render(request, 'signin_student.html')

def trainer_signin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            try:
                user.trainerprofile
            except TrainerProfile.DoesNotExist:
                messages.error(request, 'No trainer profile found for this account.')
                return render(request, 'signin_trainer.html')
            login(request, user)
            return redirect('trainer_dashboard')
        else:
            messages.error(request, 'Invalid email or password.')
            return render(request, 'signin_trainer.html')
    return render(request, 'signin_trainer.html')

def admin_signin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            try:
                user.adminprofile
            except AdminProfile.DoesNotExist:
                messages.error(request, 'No admin profile found for this account.')
                return render(request, 'signin_admin.html')
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid email or password.')
            return render(request, 'signin_admin.html')
    return render(request, 'signin_admin.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')

@student_required
def student_dashboard(request):
    return render(request, 'student_dashboard.html')

@trainer_required
def trainer_dashboard(request):
    return render(request, 'trainer_dashboard.html')

@admin_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')
