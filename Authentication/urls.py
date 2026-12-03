from django.urls import path
from .views import *

urlpatterns = [
    path('', Login, name="Login"),
    path('signup/', signup, name = "signup"),
    path('logout/', Logout, name = "logout"),
]