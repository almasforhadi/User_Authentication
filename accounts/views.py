from django.shortcuts import render, redirect
from .forms import UserRegistrationForm
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, SetPasswordForm
from django.contrib.auth import login,logout,authenticate,update_session_auth_hash
from django.views.decorators.cache import never_cache
from django.contrib import messages
from .forms import ChangeUserForm
from django.contrib.auth.decorators import login_required

# Create your views here.

def registerView(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request,'sign.html',{'form':form})



@login_required
@never_cache
def profileView(request):
    if request.user.is_authenticated:
       if request.method=='POST':
           form = ChangeUserForm(request.POST,instance=request.user)
           if form.is_valid():
               form.save()
               update_session_auth_hash(request,request.user)
               messages.success(request,'Profile updated successfully') 
               return redirect('profile')
       else:
           form = ChangeUserForm(instance=request.user)
       return render(request,'profile.html',{'form':form})
    else:
        return redirect('login')

    


@never_cache
def loginView(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = AuthenticationForm(request, data=request.POST)
            if form.is_valid():
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']
                user = authenticate(username=username, password=password)
                if user is not None:
                    login(request,user)
                    return redirect('profile')
        else:
            form = AuthenticationForm()
        return render(request,'login.html',{'form':form})
    else:
        return redirect('profile')


@never_cache
def logoutView(request):
    logout(request)
    return redirect('login')


def change_pass(request):
    if request.method=='POST':
        form = PasswordChangeForm(request.user,request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request,request.user)
            messages.success(request,'Password changed successfully')
            return redirect('profile')
    else:
        form = PasswordChangeForm(request.user)
    return render(request,'change_pass.html',{'form':form})


def set_pass(request):
    if request.method=='POST':
        form = SetPasswordForm(request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request,request.user)
            messages.success(request,'Password set successfully')
            return redirect('profile')
    else:
        form = SetPasswordForm(request.user)
    return render(request,'set_pass.html',{'form':form})
