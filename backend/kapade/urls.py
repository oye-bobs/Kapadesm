from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

router = DefaultRouter()
router.register(r"services", views.ServiceViewSet, basename="service")

urlpatterns = [
    # Auth
    path("auth/register", views.RegisterView.as_view(), name="auth-register"),
    path("auth/login", views.LoginView.as_view(), name="auth-login"),
    path("auth/refresh", TokenRefreshView.as_view(), name="auth-refresh"),
    # Users
    path("users/me", views.MeView.as_view(), name="users-me"),
    # Artisans
    path("artisans", views.ArtisanListView.as_view(), name="artisan-list"),
    path("artisans/<int:pk>/reviews", views.ArtisanReviewListView.as_view(), name="artisan-reviews"),
    # Services
    path("", include(router.urls)),
    # Jobs
    path("jobs", views.JobRequestListCreateView.as_view(), name="job-list-create"),
    path("jobs/<int:pk>", views.JobRequestDetailView.as_view(), name="job-detail"),
    path("jobs/<int:pk>/quotes", views.JobQuoteCreateView.as_view(), name="job-quote-create"),
    # Quotes
    path("quotes/<int:pk>/accept", views.QuoteAcceptView.as_view(), name="quote-accept"),
    # Bookings
    path("bookings", views.BookingListView.as_view(), name="booking-list"),
    path("bookings/<int:pk>/status", views.BookingStatusView.as_view(), name="booking-status"),
    path("bookings/<int:pk>/review", views.BookingReviewView.as_view(), name="booking-review"),
]
