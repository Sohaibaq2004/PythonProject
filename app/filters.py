from .models import *
import django_filters

class HotelFilter(django_filters.FilterSet):
    class Meta:
        model=Hotel
        fields={
            'name':['exact','icontains'],
            'starting_price':['exact','lt','gt','range']
        }
