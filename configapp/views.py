from django.db.migrations.serializer import serializer_factory
from django.shortcuts import render
from django.utils.autoreload import raise_last_exception
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from configapp.serializers import  CategorySerializer, ProductSerializer, SupplierSerializer
# ActorSerializer,
from configapp.models import  Category, Product, Supplier
# Actor,

# @api_view(['GET'])
# def hello(request):
#     data={
#         "hi":'salom'
#     }
#     return Response(data=data)
#
# @api_view(['POST'])
# def hello_post(request):
#     print(request.data)
#     return Response(data={"status":"ok"})
#
# @api_view(['GET','POST'])
# def data_get_post(request):
#     if request.method =='POST':
#         print(request.data)
#         return Response(data={"status":"ok"})
#     elif request.method=='GET':
#         data={
#             'name':'ali',
#             'surname':"vali",
#             "phone":"74554126541"
#         }
#         return Response(data=data)
#
# @api_view(["GET", "POST"])
# def actor_api(request):
#     if request.method=="GET":
#         actor=Actor.objects.all()
#         serializer=ActorSerializer(actor, many=True)
#         return Response(data=serializer.data, status=status.HTTP_200_OK)
#
#     if request.method=="POST":
#         serializer=ActorSerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#         return Response(data=serializer.data, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "POST"])
def category(request):
    if request.method == "GET":
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "POST"])
def supplier(request):
    if request.method == "GET":
        suppliers = Supplier.objects.all()
        serializer = SupplierSerializer(suppliers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = SupplierSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "POST"])
def product(request):
    if request.method == "GET":
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
