from .models import *
from rest_framework import serializers

class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model=Guest
        fields=['Name']

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Location
        fields = ['id','name', 'location_class']

class ReviewsSerializer(serializers.ModelSerializer):
    guest=GuestSerializer()
    class Meta:
        model=Reviews
        fields = ['id','review','hotel','guest']


class HotelSerializer(serializers.ModelSerializer):
    location=LocationSerializer(read_only=True,many=True)
    reviews=ReviewsSerializer(read_only=True,many=True)
    class Meta:
        model=Hotel
        fields=['id','name','rating','reviews','location','starting_price']

# class HotelSerializer(serializers.ModelSerializer):
    
#     class Meta:
#         model=Room_class
#         fields=['id','name','no_of_beds','bed_type']

class BookingSer(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields=['id']

class RoomClassSerializer(serializers.ModelSerializer):
    class Meta:
        model=Room_class
        fields=['name','no_of_beds','bed_choices','bed_type']

class RoomSerializer(serializers.ModelSerializer):
    room_class=RoomClassSerializer()
    class Meta:
        model=Room
        fields=['id','room_no','room_class','availibility']

class HotelDetailsSerializer(serializers.ModelSerializer):
    room=RoomSerializer(many=True,read_only=True)
    reviews=ReviewsSerializer(many=True,read_only=True)
    class Meta:
        model=Hotel
        fields=['id','name','room','starting_price','rating','reviews']