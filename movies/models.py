from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    title            = models.CharField(max_length=255)
    genre            = models.CharField(max_length=100)
    duration_minutes = models.IntegerField()
    release_date     = models.DateField()

    def __str__(self):
        return self.title
    
class Session(models.Model):
    movie     = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='sessions') # Se o filme for apagado, a sessão também é - cascade
    room      = models.CharField(max_length=50)  # "Sala 1", "SVIP"
    date_time = models.DateTimeField()           # Data e Hora da sessão

    def __str__(self):
        return f"{self.movie.title} - {self.room}" # leitura

class Seat(models.Model):
    session     = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='seats') # Se a sessão for apagada, os assentos também são - cascacde
    seat_code   = models.CharField(max_length=10)  # ex: "A1", "B3", "C10"
    is_reserved = models.BooleanField(default=False) # False = livre, True = ocupado

    class Meta:
        unique_together = ('session', 'seat_code') # garante que não existe "A1" duplicado na mesma sessão

    def __str__(self):
        return f"{self.seat_code} - {self.session}" # leitura

class Reservation(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations') # usuário que fez a reserva
    seat       = models.OneToOneField(Seat, on_delete=models.CASCADE, related_name='reservation') # um assento só pode ter UMA reserva
    created_at = models.DateTimeField(auto_now_add=True) # data/hora salva automaticamente

    def __str__(self):
        return f"{self.user.username} → {self.seat}" # leitura