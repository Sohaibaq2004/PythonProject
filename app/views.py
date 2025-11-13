from django.shortcuts import render
from rest_framework import generics
from .models import *
from .serializers import *
from rest_framework.permissions import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters,viewsets
from .filters import *
from datetime import datetime
from rest_framework.permissions import AllowAny
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from datetime import datetime
from .models import Room, Guest, Booking, Room_price
from django.shortcuts import get_object_or_404
from datetime import date
from .utils import *
from django.utils import timezone
# from .utils import send_sms
# Create your views here.


class GuestView(generics.ListAPIView):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer
    permission_classes=[AllowAny]

class HotelSearchView(generics.ListAPIView):
    queryset=Hotel.objects.all()
    serializer_class=HotelSerializer
    permission_classes=[AllowAny]

class LocationView(generics.ListAPIView):
    queryset=Location.objects.all()
    serializer_class=LocationSerializer
    permission_classes=[AllowAny]
    

class Reviewsview(APIView):
    permission_classes=[IsAuthenticated]
    authentication_classes=[TokenAuthentication]
    
    
    def post(self,request,hotel_id):
        try:
         hotel=Hotel.objects.get(id=hotel_id)
        except Hotel.DoesNotExist:
            return Response("Hotel doesnot exist",status=status.HTTP_404_NOT_FOUND)
        serializer=ReviewsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(guest=self.request.user,hotel=hotel)
            return Response("Review posted",status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
       

class SearchView(generics.ListAPIView):
      queryset=Hotel.objects.all()
      filter_backends=[DjangoFilterBackend,filters.OrderingFilter,filters.SearchFilter]
      serializer_class=HotelSerializer
      filterset_class=HotelFilter
      search_fields=['name']    
    #   order_filters=['name']


class BookingView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = [TokenAuthentication]
   
    def post(self, request, room_id):
        try:
            room = Room.objects.get(id=room_id)
        except Room.DoesNotExist:
            return Response({"Message": "Room not found"})

        check_in_date = request.data.get('check_in_date')
        check_out_date = request.data.get('check_out_date')
        adults = request.data.get('adults')
        children = request.data.get('children')
        double_beds=request.data.get('double_beds')
        single_beds=request.data.get('single_beds')
        category=request.data.get('category')
        

        try:
            check_in_date = datetime.strptime(check_in_date, "%Y-%m-%d").date()
            check_out_date = datetime.strptime(check_out_date, "%Y-%m-%d").date()
        except Exception:
            return Response({"Message": "Invalid date format. Use YYYY-MM-DD"})

        if check_in_date >= check_out_date:
            return Response({"Message": "Check-out must be after check-in"})
        if check_in_date < timezone.now().date():
            return Response({"Message": "Please enter a valid check-in date"})
        if int(adults) <= 0 or int(children) < 0:
            return Response({"Message": "Invalid number of guests"})
        if double_beds<=0 and single_beds<=0:
            return Response("Please enter a valid no of beds")
        
        room_check = Booking.objects.filter(
            room=room,
            check_in__lt=check_out_date,
            check_out__gt=check_in_date
        )           
        exclude=room_check.exclude(status="Cancelled")
        if exclude.exists():
            return Response({"Message": "Room is already booked for these dates"})

        if request.user.is_authenticated:
            # guest,created = Guest.objects.get_or_create(user=request.user,
            #         defaults={"Name":request.user.get_full_name, "Email":request.user.email})
            guest=Guest.objects.get(user=request.user)
        else:
            guest_name = request.data.get('Name')
            guest_email = request.data.get('email')
            guest_contact = request.data.get('contact')
            guest_CNIC=request.data.get('CNIC')

            if not guest_name or not guest_email or not guest_contact:
                return Response({"Message": "Please provide name, email, and contact"})
            
            guest = Guest.objects.create(
                # user=request.user,
                Name=guest_name,
                Email=guest_email,
                Contact=guest_contact,
                CNIC=guest_CNIC
            )
        double_bed_price=5000
        single_bed_price=3000
        room_price_calc = Room_price.objects.filter( room_class__category=category,hotel=room.hotel).first()
        #room_class__category goes to the room_class table's field category and mathces that to
        # the category entered by the user
        nights = (check_out_date - check_in_date).days #.days propery is used to extrat no of days from the duration
        
        if room_price_calc:
            total_amount= nights * room_price_calc.price + (int(double_beds) * double_bed_price) +(int(single_beds) * single_bed_price)
        else:
            total_amount=0
        print(room_price_calc)
        booking = Booking.objects.create(
            guest=guest,
            room=room,
            check_in=check_in_date,
            check_out=check_out_date,
            adults=adults,
            children=children,
            status="Approved",
            double_beds=double_beds,
            single_beds=single_beds,
            amount=total_amount
        )   
        if booking:
            room.availibility="Booked"
            # booking.amount=room_price_calc
            # booking.save()
            room.save()
            
            
        # msg = (
        #     f"Hello {guest.Name},\n"
        #     f"Your booking is confirmed!\n\n"
        #     f"Booking ID: {booking.id}\n"
        #     f"Hotel: {room.hotel.name}\n"
        #     f"Room No: {room.room_no}\n"
        #     f"Date: {datetime.now()}\n"
        #     f"Check-in-date: {check_in_date}\n"
        #     f"Check-in-date: {check_out_date}\n"
        #     f"Nights: {nights}\n"
        #     f"Total Amount: {total_amount}\n\n"
        #     f"Thank you for booking with us!"
        # )
        # print(msg)
        # send_whatsapp_message(guest_contact, msg)


        return Response({
            "Message": "Room has been booked successfully",
           "Booking_ID": booking.id,
            "Customer Name": guest.Name,
            "Email": guest.Email,
            "Phone no": guest.Contact,
            "Hotel": room.hotel.name,
            "Check_in_date": check_in_date,
            "Check_out_date": check_out_date,
            "Adults": adults,
            "Children": children,
            # "Room_class": room.room_class.category,
            "Status": booking.status,
            "Total_Amount": total_amount,
            "Double Beds":booking.double_beds,
            "SIngle Beds":booking.single_beds,
            "Category":category
            # "Amount":
        })

   
class CancelBookingView(APIView):
    permission_classes=[IsAuthenticated]
    authentication_classes=[TokenAuthentication]
    
    def delete(self,request,booking_id):
        try:
            booking=Booking.objects.get(id=booking_id)
        except Booking.DoesNotExist:
            return Response("Booking doesnt exist",status=status.HTTP_404_NOT_FOUND)
        reason=request.data.get('reason')
        booking.status="Cancelled"
        booking.room.availibility="Available"
        booking.room.save()
        booking.save()
        return Response(
                {   "Message":"booking cancelled successfully",
                    "Booking_ID":booking.id,
                    "Reason":reason,
                    'Status':booking.status
                })

class Bookings(generics.ListAPIView):
    queryset=Booking.objects.all()
    serializer_class=BookingSer



class HotelDetails(APIView):
    permission_classes = [AllowAny]
    
    def get(self,request,hotel_id):
        hotel=Hotel.objects.get(id=hotel_id)
        room=Room.objects.filter(hotel=hotel)

        for room in room:
            check_status=Booking.objects.filter(
                room=room,
                check_in__lt=datetime.today(),
                check_out__gt=datetime.today(),
                status="Approved"
            )
            if check_status.exists():
                room.availibility="Booked"
            else:
                room.availibility="Available"
            room.save()
        serializer=HotelDetailsSerializer(hotel)
        data=serializer.data
        return Response(data,status=status.HTTP_200_OK)
        