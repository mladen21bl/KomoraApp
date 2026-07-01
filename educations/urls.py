from django.urls import path
from .views import (
    EducationListView,
    EducationDetailView,
    ApplyToEducationView,
    MyEducationsView
)

urlpatterns = [
    path('', EducationListView.as_view(), name='education-list'),
    path('<int:pk>/', EducationDetailView.as_view(), name='education-detail'),
    path('<int:pk>/apply/', ApplyToEducationView.as_view(), name='education-apply'),
    path('my/', MyEducationsView.as_view(), name='my-educations'),
]