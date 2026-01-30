from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from studapp.models import StudentDb
from studapp.serializers import Student_Serializer
from rest_framework import status

# Create your views here.
class Stud_api(APIView):
    def get(self,request):
        students =StudentDb.objects.all()
        serializer =Student_Serializer(students,many=True)
        return Response(serializer.data)
    def post(self,request):
        obj = Student_Serializer(data=request.data)
        if obj.is_valid():
            obj.save()
            return Response("Data save successfully..!",status=status.HTTP_201_CREATED)
        return Response("Invalid data..!",status=status.HTTP_400_BAD_REQUEST)

    def put(self,request):
        data = request.data
        try:
            student = StudentDb.objects.get(StudId=data['StudId'])
        except StudentDb.DoesNotExist:
            return Response("Student does not exist",status=status.HTTP_404_NOT_FOUND)    
        obj = Student_Serializer(student,data=data)
        if obj.is_valid():
            obj.save()
            return Response("Data updated successfully",status=status.HTTP_200_OK)
        return Response("Invalid data",status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self,request):
        data =request.data
        try:
            student = StudentDb.objects.get(StudId=data['StudId'])
        except StudentDb.DoesNotExist:
            return Response("Student does not exist",status=status.HTTP_404_NOT_FOUND)  
        obj = Student_Serializer(student,data=data, partial=True)  
        if obj.is_valid():
            obj.save()
            return Response("Data updated successfully",status=status.HTTP_200_OK)
        return Response("Invalid data",status=status.HTTP_404_NOT_FOUND)
    
    def delete(self,request,id):
        try:
            student= StudentDb.objects.get(StudId=id)
            student.delete()
            return Response("Data deleted successfully")
        except StudentDb.DoesNotExist:
            return Response("Student does not exist")

