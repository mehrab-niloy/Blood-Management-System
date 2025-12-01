from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from accounts.permissions import IsDonor, IsAdmin
from .models import Donation
from .serializers import DonationSerializer, DonationCreateSerializer

class DonorDonationListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated, IsDonor]
    serializer_class = DonationSerializer

    def get_queryset(self):
        return Donation.objects.filter(donor=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return DonationCreateSerializer
        return DonationSerializer

    def perform_create(self, serializer):
        serializer.save(donor=self.request.user)

class AdminDonationListView(generics.ListAPIView):
    queryset = Donation.objects.all()
    serializer_class = DonationSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

class AdminDonationApproveView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def put(self, request, pk):
        try:
            donation = Donation.objects.get(pk=pk)
            donation.status = 'approved'
            donation.save()
            return Response({"message": "Donation approved"}, status=status.HTTP_200_OK)
        except Donation.DoesNotExist:
            return Response({"error": "Donation not found"}, status=status.HTTP_404_NOT_FOUND)
