from rest_framework import serializers
from configapp.models import  Category, Product, Supplier
# Movie, Actor

# class ActorSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Actor
#         fields = ['id', 'name']   # o‘zingga keraklisini yoz
#
#
# class MovieSerializer(serializers.ModelSerializer):
#     actor = ActorSerializer(many=True)
#
#     class Meta:
#         model = Movie
#         fields = ['name', 'year', 'genre', 'actor']
#         read_only_fields = ['slug']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields=['name', 'description', 'picture']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=['name', 'supplier', 'category', 'quantity_per_unit', 'unit_price', 'units_in_stock', 'units_on_order', 'reorder_level', 'discontinued']


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model=Supplier
        fields=['company_name', 'contact_name', 'contact_title', 'address', 'city', 'region', 'postal_code', 'country', 'phone', 'fax', 'homepage']

