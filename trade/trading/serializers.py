from rest_framework import serializers
from .models import Asset

class StockSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset
        fields = ["id", "symbol", "name", "price", 'avg_price']