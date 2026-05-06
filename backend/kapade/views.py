import math
from rest_framework import generics, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model, authenticate

from .models import Profile, Service, JobRequest, Quote, Booking, Review
from .serializers import (
    RegisterSerializer, UserSerializer, ProfileSerializer,
    ServiceSerializer, JobRequestSerializer, QuoteSerializer,
    BookingSerializer, ReviewSerializer,
)
from .permissions import IsArtisan, IsCustomer, IsOwner

User = get_user_model()


# ── Auth ──────────────────────────────────────────────────────────────────────

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        tokens = RefreshToken.for_user(user)
        return Response(
            {"access": str(tokens.access_token), "refresh": str(tokens)},
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get("email", "")
        password = request.data.get("password", "")
        user = authenticate(request, username=email, password=password)
        if not user:
            return Response({"detail": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)
        tokens = RefreshToken.for_user(user)
        return Response({"access": str(tokens.access_token), "refresh": str(tokens)})


# ── Current user ──────────────────────────────────────────────────────────────

class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


# ── Artisans (public listing) ─────────────────────────────────────────────────

class ArtisanListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = User.objects.filter(role="artisan")
        category = self.request.query_params.get("category")
        lat = self.request.query_params.get("lat")
        lng = self.request.query_params.get("lng")
        radius = self.request.query_params.get("radius", 10)

        if category:
            qs = qs.filter(services__category=category).distinct()

        if lat and lng:
            try:
                lat, lng, radius = float(lat), float(lng), float(radius)
                # Haversine bounding-box pre-filter (accurate enough for small radii)
                lat_delta = radius / 111.0
                lng_delta = radius / (111.0 * math.cos(math.radians(lat)))
                qs = qs.filter(
                    profile__lat__range=(lat - lat_delta, lat + lat_delta),
                    profile__lng__range=(lng - lng_delta, lng + lng_delta),
                )
            except (TypeError, ValueError):
                pass

        return qs


# ── Services ──────────────────────────────────────────────────────────────────

class ServiceViewSet(viewsets.ModelViewSet):
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = Service.objects.filter(active=True)
        category = self.request.query_params.get("category")
        search = self.request.query_params.get("search")
        if category:
            qs = qs.filter(category=category)
        if search:
            qs = qs.filter(title__icontains=search)
        return qs

    def perform_create(self, serializer):
        serializer.save(artisan=self.request.user)


# ── Jobs ──────────────────────────────────────────────────────────────────────

class JobRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = JobRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "customer":
            return JobRequest.objects.filter(customer=user)
        # artisans see all open jobs
        return JobRequest.objects.filter(status="open")

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)


class JobRequestDetailView(generics.RetrieveAPIView):
    serializer_class = JobRequestSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = JobRequest.objects.all()


class JobQuoteCreateView(generics.CreateAPIView):
    serializer_class = QuoteSerializer
    permission_classes = [IsArtisan]

    def perform_create(self, serializer):
        job = generics.get_object_or_404(JobRequest, pk=self.kwargs["pk"])
        serializer.save(artisan=self.request.user, job=job)


class QuoteAcceptView(APIView):
    permission_classes = [IsCustomer]

    def post(self, request, pk):
        quote = generics.get_object_or_404(Quote, pk=pk)
        if quote.job.customer != request.user:
            return Response(status=status.HTTP_403_FORBIDDEN)
        quote.status = "accepted"
        quote.save()
        Quote.objects.filter(job=quote.job).exclude(pk=pk).update(status="rejected")
        booking = Booking.objects.create(job=quote.job, quote=quote)
        quote.job.status = "booked"
        quote.job.save()
        return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)


# ── Bookings ──────────────────────────────────────────────────────────────────

class BookingListView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "customer":
            return Booking.objects.filter(job__customer=user)
        return Booking.objects.filter(quote__artisan=user)


class BookingStatusView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        booking = generics.get_object_or_404(Booking, pk=pk)
        new_status = request.data.get("status")
        if new_status not in dict(Booking.STATUS_CHOICES):
            return Response({"detail": "Invalid status."}, status=status.HTTP_400_BAD_REQUEST)
        booking.status = new_status
        booking.save()
        return Response(BookingSerializer(booking).data)


# ── Reviews ───────────────────────────────────────────────────────────────────

class BookingReviewView(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsCustomer]

    def perform_create(self, serializer):
        booking = generics.get_object_or_404(Booking, pk=self.kwargs["pk"])
        serializer.save(booking=booking)


class ArtisanReviewListView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        artisan_id = self.kwargs["pk"]
        return Review.objects.filter(booking__quote__artisan_id=artisan_id)
