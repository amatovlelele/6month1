from rest_framework import serializers
from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.SerializerMethodField()
    buyer_email = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ["id", "product", "product_name", "buyer_email", "quantity", "created_at"]
        read_only_fields = ["buyer", "created_at"]

    def get_product_name(self, obj):
        return obj.product.name

    def get_buyer_email(self, obj):
        return obj.buyer.email