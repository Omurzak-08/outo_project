from rest_framework import serializers
from .models import *
from django.core.validators import MinValueValidator, MaxValueValidator



class UserProfileListSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'first_name',
                  'last_name', 'status', 'profile_picture', 'phone_number']


class UserProfileDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileSimpleSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = ['username', 'first_name', 'last_name']


class CarImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImage
        fields = ['image']


class CarListSerializer(serializers.ModelSerializer):
    owner = UserProfileSimpleSerializer()
    images = CarImageSerializer(many=True, read_only=True)
    posting_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))

    good_grade = serializers.SerializerMethodField()
    count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Car
        fields = ['region', 'price', 'model', 'drive', 'type',
                  'owner', 'images', 'good_grade', 'count_rating', 'posting_date']

    def get_count_rating(self, obj):
        return obj.get_count_rating()

    def get_good_grade(self, obj):
        return obj.get_good_grade()





class CarDetailSerializer(serializers.ModelSerializer):
    posting_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    owner = UserProfileSimpleSerializer()

    class Meta:
        model = Car
        fields = ['region', 'price', 'year' ,'manufacturer', 'model', 'condition', 'cylinders', 'fuel',
                  'odometer','title_status','transmission','drive','type','paint_color','description','state', 'posting_date', 'owner']


class CarSerializer(serializers.ModelSerializer):
    owner = UserProfileSimpleSerializer()
    posting_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))

    class Meta:
        model = Car
        fields = '__all__'


class CarSimpleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Car
        fields = ['manufacturer', 'model']

class CommentListSerializer(serializers.ModelSerializer):
    car = CarSimpleSerializer()
    user = UserProfileSimpleSerializer()

    class Meta:
        model = Comment
        fields = ['id', 'car', 'user', 'rating', 'text']


class CommentDetailSerializer(serializers.ModelSerializer):
    car = CarSimpleSerializer()
    user = UserProfileSimpleSerializer()
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))

    class Meta:
        model = Comment
        fields = ['car', 'user', 'rating', 'text', 'created_date']

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class CarPriceSerializer(serializers.Serializer):
    regions = serializers.CharField(max_length=48)
    year = serializers.IntegerField(validators=[MinValueValidator(1970),MaxValueValidator(2025)])
    manufacturers = serializers.CharField(max_length=48)
    model_car  = serializers.CharField(max_length=48)
    conditions = serializers.CharField(max_length=48)
    cylinders_list = serializers.CharField(max_length=48)
    fuel_types = serializers.CharField(max_length=48)
    odometer = serializers.CharField(max_length=48)
    title_statuses = serializers.CharField(max_length=48)
    transmissions = serializers.CharField(max_length=48)
    drive_types = serializers.CharField(max_length=48)
    car_types = serializers.CharField(max_length=48)
    paint_colors = serializers.CharField(max_length=48)
    states = serializers.CharField(max_length=48)
