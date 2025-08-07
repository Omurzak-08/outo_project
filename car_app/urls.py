from .views import *
from django.urls import path, include
from rest_framework import routers

router = routers.SimpleRouter()





urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('', CarListAPIView.as_view(), name='car_list'),
    path('car/<int:pk>/', CarDetailAPIView.as_view(), name='car_detail'),
    path('car/create/', CarCreateAPIView.as_view(), name='car_create'),
    path('car/create/edit/<int:pk>/', CarEDITAPIView.as_view(), name='car_edit'),
    path('comment/', CommentListAPIView.as_view(), name='comment_list'),
    path('comment/<int:pk>/', CommentDetailAPIView.as_view(), name='comment_detail'),
    path('comment/create/', CommentCreateAPIView.as_view(), name='comment_create'),
    path('comment/create/edit/<int:pk>/', CommentEDITAPIView.as_view(), name='comment_edit'),
    path('predict/', CarPrice.as_view(), name='predict_price')
]