from rest_framework.views import APIView, status
from rest_framework.decorators import api_view, permission_classes, action, authentication_classes
from rest_framework import viewsets
from rest_framework.response import Response
from .serializers import ReviewSerializer, BookingSerializer, ListingSerializer
from .models import Listing, Booking, Review

# Create your views here.

class ListingViewset(viewsets.ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer

class BookingViewset(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class ReviewViewset(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


