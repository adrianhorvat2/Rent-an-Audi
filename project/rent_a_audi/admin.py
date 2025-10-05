from django.contrib import admin
from .models import AudiCar, Rental, Review, Payment

# Register your models here.
admin.site.register(AudiCar)
admin.site.register(Rental)
admin.site.register(Review)
admin.site.register(Payment)