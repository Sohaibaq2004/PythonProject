from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator,MaxValueValidator
# from django.db.models.signals import post_save
# from django.dispatch import receiver
from django.contrib.auth.models import User
# from .views import send_sms
# Create your models here.

class Guest(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=30)
    Email=models.EmailField()
    Contact=models.CharField(max_length=30,null=True)
    CNIC=models.IntegerField(null=True,blank=True)
    
    def __str__(self):
        return self.Name    


class Hotel(models.Model):
    name=models.CharField(max_length=30)
    starting_price=models.DecimalField(decimal_places=2,max_digits=20,default=True,null=True)
    image=models.ImageField(null=True)
    rating =models.DecimalField(decimal_places=1,max_digits=20,
     validators= [
         MinValueValidator(0),
         MaxValueValidator(5)   
     ]   )
    def __str__(self):
        return self.name

class Reviews(models.Model):
    review=models.TextField(max_length=100,default='')
    guest=models.ForeignKey(Guest,on_delete=models.CASCADE,related_name='guest')
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='reviews')
    def __str__(self):
        return self.guest.Name
    
class Payment(models.Model):
    method_choice=(
        {
            'Card':'Card',
            'Cash':'Cash'
        }
    )
    status_choice=(
        {
            'Pending':'Pending',
            'Paid':'Paid'
        }
    )
    method=models.CharField(max_length=20,choices=method_choice)
    status=models.CharField(max_length=20,choices=status_choice)


class History(models.Model):
    date=models.DateTimeField(auto_now_add=True)

class Room_class(models.Model):
    # name=models.CharField(max_length=20)
    room_cat=(
        {'Premium': 'Premium',
         'Standard':'Standard'}
    )
    category=models.CharField(choices=room_cat,max_length=20)
    # no_of_beds=models.IntegerField()

    # bed_choices=(
    #    { 'Double Bed':'Double Bed',
    #     'Single Bed':'Single Bed'}
    # )
    # bed_type=models.CharField(choices=bed_choices,max_length=20)
    
    def __str__(self):
     return self.category
class Room(models.Model):
    room_no=models.IntegerField()
    room_class=models.ForeignKey(Room_class,on_delete=models.CASCADE)
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='room')
    availibility_choices={
        "Available":"Available",
        "Booked":"Booked"
    }
    availibility=models.CharField(max_length=20,choices=availibility_choices,null=True)

    def __str__(self):
      return f"Room {self.room_no} - {self.hotel.name}"


class Room_features(models.Model):
    name=models.CharField(max_length=200)
    def __str__(self):
        return self.name
  
            #  --- Bridge Table bw "Room_class" and "Room_features"--- 
class Room_class_Features(models.Model):
    room_class=models.ForeignKey(Room_class,on_delete=models.CASCADE)
    room_features=models.ForeignKey(Room_features,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.room_class.room_cat} --- {self.room_features.name}" 
  
class Room_price(models.Model):
    price=models.DecimalField(max_digits=20,decimal_places=2)
    room_class=models.ForeignKey(Room_class,on_delete=models.CASCADE)
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,default=True,null=True)
    
    def __str__(self):
        return f" {self.hotel.name} --- {self.room_class.category} --- Rs.{self.price}"

 
class Booking(models.Model):
    guest=models.ForeignKey(Guest,on_delete=models.CASCADE)
    check_in=models.DateField(null=True,default=True)
    check_out=models.DateField(null=True,blank=True)
    adults=models.IntegerField(default=True,null=True)
    children=models.IntegerField(default=True,null=True)
    # amount=models.ForeignKey(Room_price,on_delete=models.CASCADE,default=True,null=True)
    amount=models.IntegerField(default=False)
    double_beds=models.IntegerField(null=True,default=True)
    single_beds=models.IntegerField(null=True,default=True)
    status_choice=[
    ('Cancelled', 'Cancelled'),
    ('Approved', 'Approved'),
    ('Pending', 'Pending'),
]
    status=models.CharField(max_length=20,choices=status_choice)
    room=models.ForeignKey(Room,on_delete=models.CASCADE,
                           related_name='booking',default=True,null=True)
    check_out_status=models.BooleanField(default=False)
    # payment=models.OneToOneField(Payment,on_delete=models.CASCADE)  
    def __str__(self):
        return f"Booking of room {self.room.room_no} - {self.room.hotel.name}"

                #  --- Bridge Table bw "Room" and "Booking" --- 

class Room_Booking(models.Model):
    booking=models.ForeignKey(Booking,on_delete=models.CASCADE)
    room=models.ForeignKey(Room,on_delete=models.CASCADE)
     

class Location(models.Model):
    name=models.CharField(max_length=100)
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='location')
    location_class=models.CharField(max_length=20)
    def __str__(self):
        return self.hotel.name 

# @receiver(post_save, sender=Booking)
# def send_booking_sms(sender, instance, created, **kwargs):
#     if not created and instance.status == 'confirmed':
#         message = (
#             f"Hello {instance.user.username}, your booking for room "
#             f"{instance.room.name} on {instance.date} has been confirmed. Thank you!"
#         )
#         send_sms(instance.phone_number, message)