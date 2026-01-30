from studapp.models import StudentDb
from rest_framework import serializers


class Student_Serializer(serializers.ModelSerializer):
    class Meta:
        model = StudentDb
        fields = "__all__"

        extra_kwargs = {
            'Name': {'required':True},
            'Course':{'required': True},
            'Mobile':{'required':True}
            
            
        }