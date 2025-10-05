from django.shortcuts import render, redirect
from .models import AudiCar, Rental, Payment, Review, Dispute
from .helpers import getAvailable, process_payment
from datetime import datetime,date
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.dateparse import parse_date



# Create your views here.
def index(request):
    return render(request, "rent_a_audi/index.html", {
        "cars": AudiCar.objects.all()
    })

def search(request):
    if request.method == "GET":
        #2025-02-05
        start_date = request.GET.get("start_date")
        end_date = request.GET.get("end_date")
        
        start_date_test = datetime.strptime(start_date, "%Y-%m-%d")
        end_date_test = datetime.strptime(end_date, "%Y-%m-%d")

        if end_date_test < start_date_test:
            return redirect("index")
 
        
        start_date_parsed = start_date.split("-")
        start_date_parsed = date(int(start_date_parsed[0]), int(start_date_parsed[1]), int(start_date_parsed[2]))
        end_date_parsed = end_date.split("-")
        end_date_parsed = date(int(end_date_parsed[0]), int(end_date_parsed[1]), int(end_date_parsed[2]))


        
        available_cars = getAvailable(start_date_parsed, end_date_parsed)
        
        print(start_date, end_date)
        return render(request, "rent_a_audi/search.html", context={
            "start_date": start_date,
            "end_date": end_date,
            "available_cars": available_cars,
            "start_date_parsed": start_date_parsed,
            "end_date_parsed": end_date_parsed
        })
    else:
        return
    
def all_cars(request):
    return render(request, "rent_a_audi/all_cars.html",{
        'cars': AudiCar.objects.all()
    })

@login_required
def preview_rental(request):
    if request.method == "GET":
        print(request.GET)
        start_date_string = request.GET["start_date"]
        end_date_string = request.GET["end_date"]
        car = AudiCar.objects.filter(pk = request.GET["car_id"]).first()
        
        start_date = datetime.strptime(start_date_string, "%Y-%m-%d").date()
        end_date = datetime.strptime(end_date_string, "%Y-%m-%d").date()
        
        temp_rental = Rental(
            customer = request.user,
            audi_car = car,
            rental_start_date = start_date,
            rental_end_date = end_date,
            is_active = False
        )
        
        return render(request, "rent_a_audi/rent.html",{
            'start_date': start_date,
            'end_date': end_date,
            'start_date_string': start_date_string,
            'end_date_string': end_date_string,
            'car': car,
            'price': temp_rental.calculate_price()
        })
    else:
        return redirect("index")

@login_required
def payment(request):
    if request.method == "GET":
        return redirect("index")
    
    start_date_obj = datetime.strptime(request.POST["start_date"], "%Y-%m-%d").date()
    end_date_obj = datetime.strptime(request.POST["end_date"], "%Y-%m-%d").date()
    start_date = parse_date(str(start_date_obj))
    end_date = parse_date(str(end_date_obj))
    car = AudiCar.objects.filter(pk = request.POST["car_id"]).first()
    
    credit_card_number = request.POST["credit_card_number"]
    expiration_month = request.POST["expiration_month"]
    expiration_year = request.POST["expiration_year"]
    cvc = request.POST["cvc"]
    card = process_payment(credit_card_number,
                        expiration_month,
                        expiration_year,
                        cvc)
    
    if card == "INVALID":
        return render(request, "rent_a_audi/payment.html",{
            "is_valid": False,
            "start_date": str(start_date_obj),
            "end_date": str(end_date_obj),
            "car_id": request.POST["car_id"]
        })
    else:
        new_rental = Rental(
            customer = request.user,
            audi_car = car,
            rental_start_date = start_date,
            rental_end_date = end_date
        )
        new_rental.save()
        
        new_payment = Payment(
            rental = new_rental,
            amount = new_rental.calculate_price()
        )
        new_payment.save()


        return render(request, "rent_a_audi/payment.html",{
            "is_valid": True,
            "card": card
        })

@login_required     
def rate(request):
    if request.method == "GET":
        rental = Rental.objects.get(id = request.GET["rental"])
        if rental.review.all():
            return redirect("profile")
        
        return render(request, "rent_a_audi/rate.html", {
            "rental": rental
        })
    
    if request.method == "POST":   
        graded_rental = Rental.objects.get(id = request.POST.get("rental"))
        rating = request.POST.get("rating")
        comment = request.POST.get("comment", "")
        
        new_review = Review(
            rental = graded_rental,
            comment = comment,
            rating = rating
        )
        new_review.save()
        return redirect("profile")

@login_required
def dispute(request):
    if request.method == "GET":
        rental = Rental.objects.get(id = request.GET["rental"])
        disputes = Dispute.objects.filter(rental = rental)
        for dispute in disputes:   
            if dispute.resolved == True:
                return render(request, "rent_a_audi/dispute_solution.html", {
                    "dispute":dispute
                })
        return render(request, "rent_a_audi/dispute.html", {
            "rental":rental
        })
    else:
        
        disputed_rental = Rental.objects.get(id = request.POST.get("rental"))
        dispute_text = request.POST.get("text", "")
        
        new_dispute = Dispute(rental=disputed_rental, comment=dispute_text)
        new_dispute.save()
        
        return redirect("profile")

        
@login_required
@user_passes_test(lambda u: u.is_staff)
def dispute_staff(request):
    if request.method == "GET":
        unresolved_disputes = Dispute.objects.filter(resolved=False).all()

        return render(request, "rent_a_audi/disputes_staff.html", {
            "disputes":unresolved_disputes
        })
        

    else:
        dispute = Dispute.objects.get(id = request.POST.get("dispute"))
        dispute.resolved = True
        dispute.answer = request.POST.get("answer", "")
        dispute.save()
        
        return redirect("dispute_staff")


@login_required  
@user_passes_test(lambda u: u.is_admin)
def add_car(request):
    
    if request.method == "POST":
        model_name = request.POST.get("model")
        image = request.POST.get("image")
        transmission = request.POST.get("transmission")
        mileage = request.POST.get("mileage")
        year = request.POST.get("year")
        daily_rate = request.POST.get("daily_rate")
        
        new_car = AudiCar(
            model_name = model_name,
            image_url = image,
            transmission = transmission,
            mileage = mileage,
            year = year,
            daily_rate = daily_rate
        )
        new_car.save()     

    return render(request, "rent_a_audi/new_car.html", {})