from django.urls import path

from .views import ObtainAuthToken, RegisterUser

urlpatterns = [
    path("register/", RegisterUser.as_view(), name="register"),
    path("login/", ObtainAuthToken.as_view(), name="login"),
]