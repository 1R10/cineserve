from rest_framework import serializers
from .models import Movie, Session, Seat, Reservation

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'  # id, title, genre, duration_minutes e release_date

class SessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Session
        fields = '__all__'  # id, movie, room, date_time

class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = '__all__'  # id, session, seat_code, is_reserved

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ['id', 'seat', 'created_at']  
        read_only_fields = ['created_at']  # o Django preenche os dados acima sozinho models.py created_at