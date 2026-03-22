from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.views import RegisterView
from movies.views import MovieViewSet, SessionViewSet, SeatListView, ReserveSeatView, show_home

# o router cria as rotas /{id}/ automaticamente
router = DefaultRouter()
router.register(r'movies'  , MovieViewSet  , basename='movie')
router.register(r'sessions', SessionViewSet, basename='session')

urlpatterns = [
    path('admin/', admin.site.urls)       , # área de admin
    path(''      , show_home, name='home'),

    path('', include(router.urls)),

    # rotas users
    path('users/register/'     , RegisterView.as_view()       , name='register')     , # cadastro/sign up
    path('users/login/'        , TokenObtainPairView.as_view(), name='login')        , # login (cria o Token JWT)
    path('users/token/refresh/', TokenRefreshView.as_view()   , name='token_refresh'), # renovar o Token se expirar

    # rotas seats/reservations
    path('seats/'  , SeatListView.as_view()   , name='seat-list')   , # lista de assentos 
    path('reserve/', ReserveSeatView.as_view(), name='reserve-seat'), # faz a reserva
]