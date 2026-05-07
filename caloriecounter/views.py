from django.shortcuts import render,redirect
from django.db.models import Sum
from django.contrib.auth import login,logout
from caloriecounter.forms import RegisterForm,LoginForm,UserProfileForm,CalorieForm
from caloriecounter.models import User,UserInfoModel,ConsumedCalorieModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from datetime import date
# Create your views here.

def register_page(request):
    if request.method == "POST":
        form_data = RegisterForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"Registration SuccessFully!!!")
            return redirect('login')
        else:
            messages.error(request,"You are making mistake")

    form_data =RegisterForm()

    context = {
        'form_data' : form_data,
        'form_title': 'Register Yourself in Calori Counter App',
        'form_btn' : 'Register',
    }

    return render (request,'master/base-form.html',context)


def login_page (request):
    if request.method == "POST":
        form_data = LoginForm(request,request.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            login(request,user)
            messages.success(request,'Login Successfully')
            return redirect('dashboard')
    form_data = LoginForm()

    context = {
        'form_data' : form_data,
        'form_title': 'Login Calori Counter App',
        'form_btn' : 'Login',
    }
    return render (request,'master/base-form.html',context)

def logout_page(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_page(request):


    try:
        current_user = request.user
        bmr = round(request.user.user_info.bmr,2)
    except:
        bmr = 0

    today =date.today()
    today_consumed_data = ConsumedCalorieModel.objects.filter(
        consumed_by = current_user,
        created_at__date=today
        )
    total_consumed_calories =today_consumed_data.aggregate(
            total = Sum('calorie')
            )


    less_more = bmr - (total_consumed_calories['total'] or 0)
    less_more =round(less_more,2)
    total =total_consumed_calories['total']
    if bmr> total:
        suggesstion = "Doya kore beshi kore khao nahole kintu problem hbe"
    else:
        suggesstion = "kom kha beta"




    context = {
        'required_calories' :bmr,
        'today_consumed_data' : today_consumed_data,
        'consumed_calories' : total_consumed_calories['total'] or '0',
        'less_more' : less_more,
        'suggesstion':suggesstion,
    }



    return render(request, 'dashboard.html',context)


@login_required
def profile_page (request):
    return render (request,'profile.html')

def update_profile(request):
    try:
        user_profile = UserInfoModel.objects.get(user = request.user)
    except:
        user_profile = None

    if request.method =="POST":
        form_data = UserProfileForm(request.POST,instance=user_profile)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = request.user
            if data.gender =="Male":
                data.bmr = 88.362 + (13.397 * data.weight) + (4.799 * data.height) - (5.677 * data.age)
            else:
                data.bmr = 447.593 + (9.247 * data.weight) + (3.098 * data.height) - (4.330 * data.age)
            data.save()
            messages.success(request,'Information Updated Successfully')
            return redirect('profile')


    form_data =  UserProfileForm(instance=user_profile)
    context = {
        'form_data' : form_data,
        'form_title': 'Update profile Information',
        'form_btn' : 'Update',
    }
    return render (request,'master/base-form.html',context)


def calorie_consume_list (request):
    consumed_calorie = ConsumedCalorieModel.objects.filter(consumed_by = request.user)
    context = {
        'consumed_calorie':consumed_calorie

    }
    return render(request,'consume_calorie.html',context)

def add_consumed_calorie(request):
    if request.method =="POST":
        form_data = CalorieForm(request.POST)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.consumed_by = request.user
            data.save ()
            messages.success(request,"Success!!!")
    form_data = CalorieForm()
    context = {
        'form_data' : form_data,
        'form_title': 'Add Consumed Calorie',
        'form_btn' : 'Add',
    }

    return render(request,'master/base-form.html',context)
def update_consumed_calorie(request,id):
    try:
        consumed_data = ConsumedCalorieModel.objects.get(id=id)
    except:
        consumed_data = None

    if request.method =="POST":
        form_data = CalorieForm(request.POST,instance=consumed_data)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.consumed_by = request.user
            data.save ()
            messages.success(request,"Success!!!")
            return redirect('calorie_consume_list')
    form_data = CalorieForm(instance=consumed_data)
    context = {
        'form_data' : form_data,
        'form_title': 'Update Consumed Calorie',
        'form_btn' : 'Update',
    }

    return render(request,'master/base-form.html',context)


def delete_consumed_calorie(request,id):
    try:
        consumed_data = ConsumedCalorieModel.objects.get(id=id)
    except:
        consumed_data = None
    consumed_data.delete()
    messages.success(request,'Successfully Delete !!!')
    return redirect('calorie_consume_list')

