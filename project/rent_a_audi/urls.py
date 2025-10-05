from django.urls import path

from . import views
urlpatterns = [
    path("", views.index, name="index"),
    path("search", views.search, name="search"),
    path("all_cars", views.all_cars, name="all_cars"),
    path("rent", views.preview_rental, name="rent"),
    path("payment", views.payment, name="payment"),
    path("rate", views.rate, name="rate"),
    path("dispute", views.dispute, name="dispute"),
    path("add_car", views.add_car, name="add_car"),
    
    
    path("dispute_staff", views.dispute_staff, name="dispute_staff"),
]