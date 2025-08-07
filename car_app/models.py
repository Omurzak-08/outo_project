from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.fields import ImageField
from django.core.validators import MinValueValidator, MaxValueValidator


STATUS_CHOICES = (
    ('seller', 'seller'),
    ('buyer', 'buyer'),
)


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG', null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    registered_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES)


    def __str__(self):
        return f'{self.last_name}, {self.first_name}'

class Car(models.Model):
    region = models.CharField(max_length=48)
    price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    year = models.PositiveSmallIntegerField(validators=[MinValueValidator(1970), MaxValueValidator(2025)])
    manufacturer = models.CharField(max_length=32)
    model = models.CharField(max_length=32)
    condition = models.CharField(max_length=32)
    cylinders = models.CharField(max_length=32)
    fuel = models.CharField(max_length=32)
    odometer = models.CharField(max_length=32)
    title_status = models.CharField(max_length=32)
    transmission = models.CharField(max_length=32)
    drive = models.CharField(max_length=32)
    type = models.CharField(max_length=32)
    paint_color = models.CharField(max_length=32)
    description = models.TextField()
    state = models.CharField(max_length=32)
    posting_date = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)


    def get_count_rating(self):
        ratings = self.reviews.all()
        if ratings.exists():
            if ratings.count() > 3:
                return '3+'
            return ratings.count()
        return 0

    def get_good_grade(self):
        ratings = self.reviews.all()
        if ratings.exists():
            total_people = 0
            for i in ratings:
                if i.rating > 3:
                    total_people += 1
            return f'{round((total_people * 100) / ratings.count(), 1)}%'
        return '0%'

    def __str__(self):
        return f'{self.region}, {self.price}, {self.model}, {self.manufacturer} '


class CarImage(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='car_images/')

    def __str__(self):
        return f"Image for {self.car}"


class Comment(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=True, blank=True)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 11)])
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.car}, {self.user}'
