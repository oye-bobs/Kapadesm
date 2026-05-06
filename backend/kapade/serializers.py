from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Profile, Service, JobRequest, Quote, Booking, Review

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["email", "password", "phone", "role"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.username = validated_data["email"]
        user.set_password(password)
        user.save()
        Profile.objects.create(user=user)
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "phone", "role", "first_name", "last_name"]
        read_only_fields = ["id", "email", "role"]


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ["id", "user", "name", "avatar_url", "bio", "skills", "lat", "lng", "radius_km"]
        read_only_fields = ["id", "user"]


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            "id", "artisan", "category", "title", "description",
            "price_type", "price_value", "photos", "active", "created_at",
        ]
        read_only_fields = ["id", "artisan", "created_at"]


class JobRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobRequest
        fields = [
            "id", "customer", "category", "description", "lat", "lng",
            "status", "created_at",
        ]
        read_only_fields = ["id", "customer", "status", "created_at"]


class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = ["id", "job", "artisan", "message", "price", "status", "created_at"]
        read_only_fields = ["id", "artisan", "status", "created_at"]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "job", "quote", "status", "start_time", "end_time", "created_at"]
        read_only_fields = ["id", "created_at"]


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "booking", "rating", "comment", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_rating(self, value):
        if not 1 <= value <= 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value
