from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.contrib.auth.views import LogoutView


app_nam = 'accounts'
urlpatterns = [
    path("profile/", views.profile, name="profile"),
    path("sign-up", views.SignUpView.as_view(), name="signup"),
    path('logout/', LogoutView.as_view(next_page='index'), name='logout'),
    path('manage_staff/', views.manage_staff , name='manage_staff'),
    path('fire/', views.fire , name='fire'),
    path('hire/', views.hire , name='hire'),
]
