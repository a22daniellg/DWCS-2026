from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # Auth
    path('accounts/signup/', views.signupuser, name='signup'),
    path('accounts/login/', views.loginuser, name='login'),
    path('accounts/logout/', views.logoutuser, name='logout'),
    
]