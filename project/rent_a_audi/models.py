from django.db import models
from accounts.models import Roles
from accounts.models import User
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.
# Link for images https://www.audiusa.com/en/
class AudiCar(models.Model):
    
    TRANSMISSION_CHOICES = [
        ('Automatic', 'Automatic'),
        ('Manual', 'Manual'),
    ]
        
    model_name = models.CharField(max_length=100)
    image_url = models.CharField(max_length=512)
    transmission = models.CharField(max_length=200, choices=TRANSMISSION_CHOICES)
    mileage = models.IntegerField()
    year = models.IntegerField()
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"Car #{self.id} - {self.model_name}"


class Rental(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': Roles.CUSTOMER})
    audi_car = models.ForeignKey(AudiCar, on_delete=models.CASCADE)
    rental_start_date = models.DateField()
    rental_end_date = models.DateField()
    is_active = models.BooleanField(default=False)
    
    def calculate_price(self):
        return (self.rental_end_date - self.rental_start_date).days * self.audi_car.daily_rate
    
    def start_rental(self):
        self.is_active = True
        self.audi_car.available = False
        self.audi_car.save()
    
    def end_rental(self):
        self.is_active = False
        self.audi_car.available = True
        self.audi_car.save()

    def __str__(self):
        return f"Rental #{self.id} - {self.customer} - {self.audi_car}"


class Review(models.Model):
    rental = models.ForeignKey(Rental, on_delete=models.CASCADE, related_name="review")
    comment = models.TextField()
    rating = models.IntegerField(
        validators=[
            MaxValueValidator(5),
            MinValueValidator(1)
        ]
    )

    def __str__(self):
        return f"Review #{self.id} - {self.rental.customer} - {self.rental.audi_car}"


class Payment(models.Model):
    rental = models.ForeignKey(Rental, on_delete=models.CASCADE)
    payment_date = models.DateField(auto_now_add=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Payment #{self.id} - {self.rental} - {self.amount}"

class Dispute(models.Model):
    rental = models.ForeignKey(Rental, on_delete=models.CASCADE, related_name="dispute")
    dispute_date = models.DateField(auto_now_add=True)
    comment = models.TextField()
    resolved = models.BooleanField(default=False)
    answer = models.TextField(default="")
    def __str__(self):
        return f"Dispute #{self.id} - {self.rental} - {self.comment}"