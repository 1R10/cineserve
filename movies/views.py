from rest_framework import generics, viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.core.cache import cache
from django.http import HttpResponse
from .models import Movie, Session, Seat, Reservation
from .serializers import MovieSerializer, SessionSerializer, SeatSerializer, ReservationSerializer

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsAuthenticatedOrReadOnly] # Trava de segurança

class SessionViewSet(viewsets.ModelViewSet):
    serializer_class = SessionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Session.objects.all()
        movie_id = self.request.query_params.get('movie') # Olha se tem movie na URL
        if movie_id is not None:
            queryset = queryset.filter(movie_id=movie_id)
        return queryset

class SeatListView(generics.ListAPIView):
    serializer_class = SeatSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        session_id = self.request.query_params.get('session') # verif sessions
        return Seat.objects.filter(session_id=session_id)

class ReserveSeatView(APIView):
    permission_classes = [IsAuthenticated] # reserva apenas logado

    def post(self, request):
        seat_id = request.data.get('seat_id') # pega o seat_id no request

        # verifica se o assento existe no banco
        try:
            seat = Seat.objects.get(id=seat_id)
        except Seat.DoesNotExist:
            return Response({'error': 'Assento não encontrado.'}, status=404)

        # verifica se já foi reservado definitivamente
        if seat.is_reserved:
            return Response({'error': 'Assento já reservado.'}, status=400)

        # verifica se alguém está reservando agora
        redis_key = f"seat_lock_{seat_id}" # chave única por assento
        if cache.get(redis_key):
            return Response({'error': 'Assento temporariamente bloqueado. Tente em instantes.'}, status=400)

        cache.set(redis_key, request.user.id, timeout=300) # 5 min

        seat.is_reserved = True # cria a reserva no banco
        seat.save()
        Reservation.objects.create(user=request.user, seat=seat)
        cache.delete(redis_key) # limpa o cache. tem no banco

        return Response({'message': f'Assento {seat.seat_code} reservado com sucesso!'}, status=201)


def show_home(request):
    html = """
    <div style="font-family: Arial, sans-serif; padding: 20px;">
        <h1>Bem-vindo à API do CineServe!</h1>
        <p>Teste Técnico B2BIT - Estágio backend - Ryan Guilherme @oisouryan</p>
        <ul>
            <li><a href="/movies/">Acessar Filmes</a></li>
            <li><a href="/sessions/">Acessar Sessões</a></li>
            <li><a href="/admin/">Painel do Administrador</a></li>
        </ul>
    </div>
    """
    return HttpResponse(html)