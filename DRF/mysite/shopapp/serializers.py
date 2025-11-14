from rest_framework import serializers

from .models import Product, Order, User


class UserSingleNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username"]


class ProductSingleNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name"]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            "pk",
            "name",
            "description",
            "price",
            "discount",
            "created_at",
            "archived",
            "preview",
        )


class OrderSerializer(serializers.ModelSerializer):
    user = UserSingleNameSerializer()
    products = ProductSingleNameSerializer(many=True)

    class Meta:
        model = Order
        fields = (
            "pk",
            "user",
            "delivery_address",
            "promocode",
            "products",
            "receipt",
            "created_at",
        )
        depth = 1
