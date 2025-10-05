from django.shortcuts import render, redirect
from django.views import generic
from .admin import UserCreationForm
from django.urls import reverse, reverse_lazy
from django.contrib.auth import logout
from rent_a_audi.models import Rental, Payment
from .models import User, Roles


def profile(request):
    if request.user.is_authenticated:
        if request.user.is_admin:
            payments = Payment.objects.all()
            total_money = sum(payments.values_list('amount', flat=True))
            return render(request, "registration/admin_profile.html", {
                "total_money": total_money
            })
        if request.user.is_staff:
            return render(request, "registration/staff_profile.html", {})
        
        all_rentals = Rental.objects.filter(customer = request.user)
        return render(request, "registration/profile.html", {
            "rentals": all_rentals
        })
    else:
        return redirect('login')


class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

def logout_view(request):
    logout(request)
    return redirect('index')

def manage_staff(request):
    if not request.user or request.user.is_admin:
        redirect("/")
    
    all_employees = User.objects.filter(role = Roles.EMPLOYEE)
    all_customers = User.objects.filter(role = Roles.CUSTOMER)
    return render(request, "registration/manage_staff.html", {
        "employees": all_employees,
        "customers": all_customers
    })

def fire(request):
    if not request.user.is_admin:
        redirect("/")
    
    user_to_fire = User.objects.get(username = request.POST["user_username"])
    user_to_fire.role = Roles.CUSTOMER
    user_to_fire.save()
    return redirect("manage_staff")

def hire(request):
    if not request.user.is_admin:
        redirect("/")
    
    user_to_hire = User.objects.get(username = request.POST["user_username"])
    user_to_hire.role = Roles.EMPLOYEE
    user_to_hire.save()
    return redirect("manage_staff")