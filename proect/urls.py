from django.urls import path
from .views import StudyRequestCreateView, JobRequestCreateView, ContactInfoView

urlpatterns = [
    path('study/', StudyRequestCreateView.as_view()),
    path('job/', JobRequestCreateView.as_view()),
    path('contacts/', ContactInfoView.as_view()),
]
