from django.contrib import admin
from rest_framework.authtoken.models import Token
from .models import *
# Register your models here.
admin.site.register(Guest)
admin.site.register(Hotel)
admin.site.register(Reviews)
admin.site.register(Location)
admin.site.register(Booking)
admin.site.register(Room_Booking)
admin.site.register(Room)
admin.site.register(Room_class)
admin.site.register(Room_class_Features)
admin.site.register(Room_features)
admin.site.register(Room_price)
admin.site.register(History)
admin.site.register(Payment)



