from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from accounts.permissions import IsDonor, IsAdmin
from .models import BloodRequest
from .serializers import BloodRequestSerializer

class DonorBloodRequestListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated, IsDonor]

    def get_queryset(self):
        return BloodRequest.objects.filter(requester=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BloodRequestCreateSerializer
        return BloodRequestSerializer

    def perform_create(self, serializer):
        serializer.save(requester=self.request.user)

class AdminBloodRequestListView(generics.ListAPIView):
    queryset = BloodRequest.objects.all()
    serializer_class = BloodRequestSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

class AdminBloodRequestApproveView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def put(self, request, pk):
        try:
            blood_request = BloodRequest.objects.get(pk=pk)
            blood_request.status = 'approved'
            blood_request.save()
            return Response({"message": "Request approved"}, status=status.HTTP_200_OK)
        except BloodRequest.DoesNotExist:
            return Response({"error": "Request not found"}, status=status.HTTP_404_NOT_FOUND)

class AdminBloodRequestRejectView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def put(self, request, pk):
        try:
            blood_request = BloodRequest.objects.get(pk=pk)
            blood_request.status = 'rejected'
            blood_request.save()
            return Response({"message": "Request rejected"}, status=status.HTTP_200_OK)
        except BloodRequest.DoesNotExist:
            return Response({"error": "Request not found"}, status=status.HTTP_404_NOT_FOUND)
