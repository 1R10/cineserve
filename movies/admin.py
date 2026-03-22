from django.contrib import admin
from .models import Movie, Session, Seat, Reservation

# lembrar de registrar aqui se não n aparece na area de adm. foram lindas horas perdidas 

admin.site.register(Movie)
admin.site.register(Session)
admin.site.register(Seat)
admin.site.register(Reservation)