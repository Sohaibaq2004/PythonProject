from django.urls import path,include
from .views import *
urlpatterns = [
    path('hotels/',HotelSearchView.as_view()),
    path('location/',LocationView.as_view()),
    path('reviews/<int:hotel_id>/',Reviewsview.as_view()),
    path('hotels/search/',SearchView.as_view(),name='hotel-search'),
    path('booking/<int:room_id>/',BookingView.as_view(),name='booking'),
    path('booking/cancel/<int:booking_id>/',CancelBookingView.as_view(),name='booking'),
    path('bookings/',Bookings.as_view(),name='booking'),
    path('hotels/details/<int:hotel_id>/',HotelDetails.as_view()),
]
    