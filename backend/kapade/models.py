from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_ARTISAN = "artisan"
    ROLE_CUSTOMER = "customer"
    ROLE_CHOICES = [
        (ROLE_ARTISAN, "Artisan"),
        (ROLE_CUSTOMER, "Customer"),
    ]

    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=ROLE_CUSTOMER)

    def __str__(self):
        return f"{self.email} ({self.role})"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    name = models.CharField(max_length=120, blank=True)
    avatar_url = models.URLField(blank=True)
    bio = models.TextField(blank=True)
    skills = models.JSONField(default=list, blank=True)
    lat = models.FloatField(null=True, blank=True)
    lng = models.FloatField(null=True, blank=True)
    radius_km = models.FloatField(default=10)

    def __str__(self):
        return f"Profile({self.user.email})"


CATEGORY_CHOICES = [
    ("carpentry", "Carpentry"),
    ("plumbing", "Plumbing"),
    ("electrical", "Electrical"),
    ("welding", "Welding"),
    ("mechanics", "Mechanics"),
    ("other", "Other"),
]


class Service(models.Model):
    PRICE_HOURLY = "hourly"
    PRICE_FIXED = "fixed"
    PRICE_TYPE_CHOICES = [(PRICE_HOURLY, "Hourly"), (PRICE_FIXED, "Fixed")]

    artisan = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="services", limit_choices_to={"role": "artisan"}
    )
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price_type = models.CharField(max_length=10, choices=PRICE_TYPE_CHOICES, default=PRICE_HOURLY)
    price_value = models.DecimalField(max_digits=10, decimal_places=2)
    photos = models.JSONField(default=list, blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class JobRequest(models.Model):
    STATUS_OPEN = "open"
    STATUS_QUOTED = "quoted"
    STATUS_BOOKED = "booked"
    STATUS_DONE = "done"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_OPEN, "Open"),
        (STATUS_QUOTED, "Quoted"),
        (STATUS_BOOKED, "Booked"),
        (STATUS_DONE, "Done"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    customer = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="job_requests", limit_choices_to={"role": "customer"}
    )
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    description = models.TextField()
    lat = models.FloatField(null=True, blank=True)
    lng = models.FloatField(null=True, blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default=STATUS_OPEN)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Job#{self.pk} by {self.customer.email}"


class Quote(models.Model):
    STATUS_PENDING = "pending"
    STATUS_ACCEPTED = "accepted"
    STATUS_REJECTED = "rejected"
    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_ACCEPTED, "Accepted"),
        (STATUS_REJECTED, "Rejected"),
    ]

    job = models.ForeignKey(JobRequest, on_delete=models.CASCADE, related_name="quotes")
    artisan = models.ForeignKey(User, on_delete=models.CASCADE, related_name="quotes")
    message = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Quote#{self.pk} for Job#{self.job_id}"


class Booking(models.Model):
    STATUS_PENDING = "pending"
    STATUS_CONFIRMED = "confirmed"
    STATUS_IN_PROGRESS = "in_progress"
    STATUS_COMPLETED = "completed"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_IN_PROGRESS, "In Progress"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    job = models.OneToOneField(JobRequest, on_delete=models.CASCADE, related_name="booking")
    quote = models.OneToOneField(Quote, on_delete=models.CASCADE, related_name="booking")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default=STATUS_PENDING)
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking#{self.pk}"


class Review(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name="review")
    rating = models.PositiveSmallIntegerField()  # 1-5
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review#{self.pk} ({self.rating}/5)"
