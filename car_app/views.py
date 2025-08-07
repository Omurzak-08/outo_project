from .serializers import *
from .models import *
from rest_framework import viewsets, generics, status, views
from rest_framework.response import Response
from .paginations import CarNumberPagination
from .filters import CarFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from.permissions import CreateCar, CreateComment, OwnerOnly
import  joblib
from django.conf import settings
import os

model_path = os.path.join(settings.BASE_DIR, 'model_xgb.pkl')
model = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (12).pkl')
scaler = joblib.load(scaler_path)

regions = [
    'henderson', 'murfree', 'franklin', 'clarksville', 'knoxville',
    'nashville', 'gallatin', 'brentwood', 'memphis'
]

manufacturers = [
    'ford', 'chevrolet', 'toyota', 'honda', 'nissan',
    'bmw', 'hyundai', 'kia', 'other'
]

model_car = [
    'focus', 'accord', 'x5', 'elantra', 'ilx', 'navigator',
    'cherokee', 'altima', 'soul', 'escalade esv',
    'navigator i select', 'q60', 'ilx premium pkg', 'q8', 'corolla'
]

conditions = [
    'excellent', 'like new', 'good', 'fair', 'salvage'
]

cylinders_list = [
    '3 cylinders', '4 cylinders', '5 cylinders',
    '6 cylinders', '8 cylinders', '10 cylinders'
]

fuel_types = [
    'gas', 'electric', 'hybrid', 'diesel', 'other'
]

title_statuses = [
    'clean', 'missing', 'rebuilt', 'lien', 'salvage'
]

transmissions = [
    'automatic', 'manual', 'cvt', 'other'
]

drive_types = [
    'fwd', 'rwd', 'awd', '4wd', 'other'
]

car_types = [
    'van', 'SUV', 'convertible', 'hatchback',
    'wagon', 'pickup', 'coupe', 'other'
]

paint_colors = [
    'yellow', 'purple', 'black', 'blue', 'silver',
    'green', 'orange', 'red', 'white', 'gray'
]

states = [
    'ky', 'ms', 'al', 'tn', 'ga', 'ar'
]


class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class UserProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)



class CarListAPIView(generics.ListAPIView):
    queryset = Car.objects.all()
    serializer_class = CarListSerializer
    pagination_class = CarNumberPagination
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = CarFilter
    search_fields = ['manufacturer',]
    ordering_fields = ['posting_date',]



class CarDetailAPIView(generics.RetrieveAPIView):
    queryset = Car.objects.all()
    serializer_class = CarDetailSerializer



class CarCreateAPIView(generics.CreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [CreateCar]



class CarEDITAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [CreateCar, OwnerOnly]


class CommentListAPIView(generics.ListAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentListSerializer


class CommentDetailAPIView(generics.RetrieveAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentDetailSerializer


class CommentCreateAPIView(generics.CreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [CreateComment]


class CommentEDITAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [CreateComment, OwnerOnly]


class CarPrice(views.APIView):

    def post(self, request):
        instance = CarPriceSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_model = data.pop('model_car')
            model1_0 = [1 if new_model == name else 0 for name in model_car]

            new_region = data.pop('regions')
            region1_0 = [1 if new_region == name else 0 for name in regions]

            new_manufacturers = data.pop('manufacturers')
            manufacturers1_0 = [1 if new_manufacturers == name else 0 for name in manufacturers]

            new_conditions = data.pop('conditions')
            conditions1_0 = [1 if new_conditions == name else 0 for name in conditions]

            new_cylinders_list = data.pop('cylinders_list')
            cylinders_list1_0 = [1 if new_cylinders_list == name else 0 for name in cylinders_list]

            new_fuel_types = data.pop('fuel_types')
            fuel_types1_0 = [1 if new_fuel_types == name else 0 for name in fuel_types]

            new_title_statuses = data.pop('title_statuses')
            title_statuses1_0 = [1 if new_title_statuses == name else 0 for name in title_statuses]

            new_transmissions = data.pop('transmissions')
            transmissions1_0 = [1 if new_transmissions == name else 0 for name in transmissions]

            new_drive_types = data.pop('drive_types')
            drive_types1_0 = [1 if new_drive_types == name else 0 for name in drive_types]

            new_car_types = data.pop('car_types')
            car_types1_0 = [1 if new_car_types == name else 0 for name in car_types]

            new_paint_colors = data.pop('paint_colors')
            paint_colors1_0 = [1 if new_paint_colors == name else 0 for name in paint_colors]

            new_states = data.pop('states')
            states1_0 = [1 if new_states == name else 0 for name in states]

            features = (list(data.values()) + model1_0 + region1_0 + manufacturers1_0 + conditions1_0 + cylinders_list1_0
            + fuel_types1_0 + title_statuses1_0 + transmissions1_0 + drive_types1_0 + car_types1_0 + paint_colors1_0 + states1_0)

            scaled = scaler.transform([features])
            pred = model.predict(scaled)[0]
            return Response({'Predict Price': pred}, status.HTTP_200_OK)
        return Response(instance.errors,status=status.HTTP_400_BAD_REQUEST)