from rest_framework import generics
from .models import StudyRequest, JobRequest, ContactInfo
from .serializers import StudyRequestSerializer, JobRequestSerializer, ContactInfoSerializer

class StudyRequestCreateView(generics.CreateAPIView):
    queryset = StudyRequest.objects.all()
    serializer_class = StudyRequestSerializer

class JobRequestCreateView(generics.CreateAPIView):
    queryset = JobRequest.objects.all()
    serializer_class = JobRequestSerializer

class ContactInfoView(generics.ListAPIView):
    queryset = ContactInfo.objects.all()
    serializer_class = ContactInfoSerializer
