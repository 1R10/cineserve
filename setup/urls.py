from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.views import RegisterView

urlpatterns = [
    path('admin/', admin.site.urls), # area normal de admin
    path('users/register/', RegisterView.as_view(), name='register'),               # cadastro/sign up
    path('users/login/', TokenObtainPairView.as_view(), name='login'),              # login (cria o Token JWT)
    path('users/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'), #  renovar o Token se expirar
]

