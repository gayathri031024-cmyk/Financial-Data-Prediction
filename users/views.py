from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, HttpResponse
from django.contrib import messages
from .forms import UserRegistrationForm
from .models import UserRegistrationModel
import pandas as pd
import numpy as np


# Create your views here.


def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            print("Invalid form")
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})


def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        print("Login ID = ", loginid, ' Password = ', pswd)
        try:
            check = UserRegistrationModel.objects.get(
                loginid=loginid, password=pswd)
            status = check.status
            print('Status is = ', status)
            if status == "activated":
                request.session['id'] = check.id
                request.session['loggeduser'] = check.name
                request.session['loginid'] = loginid
                request.session['email'] = check.email
                print("User id At", check.id, status)
                return render(request, 'users/UserHomePage.html', {})
            else:
                messages.success(request, 'Your Account Not at activated')
                return render(request, 'UserLogin.html')
        except Exception as e:
            print('Exception is ', str(e))
            pass
        messages.success(request, 'Invalid Login id and password')
    return render(request, 'UserLogin.html', {})


def UserHome(request):
    return render(request, 'users/UserHomePage.html', {})


def Dataset(request):
    import os
    from django.conf import settings
    path = os.path.join(settings.MEDIA_ROOT, "tesla.csv")
    df = pd.read_csv(path)
    print("MYDF")
    # df = pd.read_csv(r"media\TSLA.csv")
    print(df.head())
    print(df.info())
    print(df.describe())
    df = df.to_html()
    return render(request, 'users/table.html', {'data': df})


def user_machine_learning(request):
    from .linear_regression import linear_regression as lr

    context = {
        'mean_absolute_error': lr.MEAN_ABSOLUTE_ERROR,
        'mean_squared_error': lr.MEAN_SQUARED_ERROR,
        'root_mean_squared_error': lr.ROOT_MEAN_SQUARED_ERROR,
    }
    return render(request, 'users/user_classification.html', context)


def lstm(request):
    from .lstm import lstm
    # print(lstm)
    context = {
        "mean_squared_error_train": lstm.mean_squared_error_train,
        "mean_squared_error_test": lstm.mean_squared_error_test,

    }
    return render(request, 'users/lstm.html', context)
