from django.urls import path

from .views import (
    MappingListCreateView,
    MappingDeleteView,
    PatientDoctorsView
)

urlpatterns = [
    path('', MappingListCreateView.as_view()),
    path('<int:id>/', MappingDeleteView.as_view()),
    path('patient/<int:patient_id>/', PatientDoctorsView.as_view()),
]