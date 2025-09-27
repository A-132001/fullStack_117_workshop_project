from django.shortcuts import render
from .models import Product
from .serializers import ProductSerializer
from django.contrib.auth.models import User
from rest_framework import permissions
from rest_framework.generics import ListCreateAPIView,RetrieveAPIView

class ProductListCreateView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def perform_create(self, serializer):
        # if self.request.user:
        #     serializer.save(created_by = self.request.user)
        # else:
        serializer.save(created_by = User.objects.get(id = 1))
            
        

class ProductDetailView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

