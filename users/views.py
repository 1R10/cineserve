# Achei o rest bem diferente por não precisar do render from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import UserSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,) # permite que qualquer pessoa acesse a rota de cadastro
    serializer_class = UserSerializer