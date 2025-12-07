from rest_framework import serializers
from .models import Product

# Full version (heavy)
class ProductFullSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

# Lightweight version
class ProductLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price"]  # Minimal fields
