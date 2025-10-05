from .models import AudiCar, Rental
import datetime

def isDateTaken(taken_start_date, taken_end_date, start_rent, end_rent):
    if start_rent > taken_start_date and start_rent < taken_end_date:
        return True
    if end_rent > taken_start_date and end_rent < taken_end_date:
        return True
    return False

def getAvailable(start_date, end_date):
    cars = AudiCar.objects.filter(available=True).all()
    available_cars = []
  
   
    
    for car in cars:
        unavailable_dates = 0
        active_rents = Rental.objects.filter(audi_car=car)
        
        if active_rents:
            for active_rent in active_rents:
                if isDateTaken(active_rent.rental_start_date, 
                              active_rent.rental_end_date,
                              start_date,
                              end_date):
                    unavailable_dates = 1
                    break
            if unavailable_dates == 0:
                available_cars.append(car)
        else:
            available_cars.append(car)
        
    return available_cars

def process_payment(credit_card_number,
                    expiration_month,
                    expiration_year,
                    cvc):
    if check_valid_cvc(cvc) and check_valid_expiration_date(expiration_month, expiration_year):
        return credit_card_validator(credit_card_number)
    else:
        return "INVALID"

def check_valid_expiration_date(expiration_month, expiration_year):
    now = datetime.datetime.now()
    
    if not expiration_month.isdigit() or not expiration_year.isdigit():
        return False
    elif 1 > int(expiration_month) or int(expiration_month) > 12 or now.year > int(expiration_year):
        return False
    elif int(expiration_month) <= now.month and now.year == int(expiration_year):
        return False
    return True
        
def check_valid_cvc(cvc):
    return cvc.isdigit()  
        
def credit_card_validator(number):
    if not number.isdigit():
        return "INVALID"
    number = int(number)
    n = number
    summ = 0
    c = 0
    while (n > 1):
        if (c % 2 != 0):
            x = (n % 10) * 2
            if x > 9:
                summ += x % 10
                summ += x // 10
            else:
                summ += x
        else:
            summ += n % 10
        n = n // 10
        c += 1
    if summ % 10 == 0:
        first = number
        digits = 2
        while first > 100:
            first = first // 10
            digits += 1

        # Checking how many digits, what are first digits and is calculation correct
        if ((digits == 15) and ((first == 34) or (first == 37))):
            return "AMEX"
        elif ((digits == 16) and ((first > 50) and (first < 56))):
            return "MASTERCARD"
        elif ((digits == 13 or digits == 16) and (first > 39 and first < 50)):
            return "VISA"
        else:
            return "INVALID"
    return "INVALID"