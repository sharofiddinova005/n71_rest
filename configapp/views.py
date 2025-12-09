from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def hello(request):
    data={
        "hi":'salom'
    }
    return Response(data=data)

@api_view(['POST'])
def hello_post(request):
    print(request.data)
    return Response(data={"status":"ok"})

@api_view(['GET','POST'])
def data_get_post(request):
    if request.method =='POST':
        print(request.data)
        return Response(data={"status":"ok"})
    elif request.method=='GET':
        data={
            'name':'ali',
            'surname':"vali",
            "phone":"74554126541"
        }
        return Response(data=data)
