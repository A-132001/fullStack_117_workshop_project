from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics,permissions
from .serializers import UserSerializer,RegisterSerializer
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    
class LoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        response =  super().post(request, *args, **kwargs)
        token = Token.objects.get(key= response.data['token'])
        return Response({"token":token.key,"username":token.user.username})        
