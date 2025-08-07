from django_filters import FilterSet
from .models import Car


class CarFilter(FilterSet):
    class Meta:
        model = Car
        fields = {
            'price': ['gt', 'lt'],
            'model': ['exact'],
            'year': ['gt', 'lt'],
            'drive': ['exact'],
            'paint_color': ['exact'],
            'condition': ['exact'],
            'fuel': ['exact'],
            'cylinders': ['exact'],
            'odometer': ['exact'],
        }
