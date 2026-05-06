from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Profile, Service, JobRequest, Quote, Booking, Review


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ["email", "role", "phone", "is_staff"]
    fieldsets = BaseUserAdmin.fieldsets + (  # type: ignore[operator]
        ("Kapade", {"fields": ("phone", "role")}),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ["user", "name", "lat", "lng"]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["title", "artisan", "category", "price_value", "active"]
    list_filter = ["category", "active"]


@admin.register(JobRequest)
class JobRequestAdmin(admin.ModelAdmin):
    list_display = ["id", "customer", "category", "status", "created_at"]
    list_filter = ["status", "category"]


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ["id", "job", "artisan", "price", "status"]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["id", "job", "quote", "status", "start_time"]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["id", "booking", "rating", "created_at"]
