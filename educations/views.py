from rest_framework import generics
from .models import Education, UserEducation
from .serializers import EducationSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.utils import timezone


class MyEducationsView(APIView):

    def get(self, request):

        user = request.user

        # fallback za demo (ako nema JWT auth)
        if not user.is_authenticated:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            user = User.objects.first()

        user_educations = UserEducation.objects.filter(user=user).select_related('education')

        data = []

        for ue in user_educations:
            edu = ue.education
            data.append({
                "id": edu.id,
                "title": edu.title,
                "date": edu.date,
                "points": edu.points,
                "description": edu.description,
            })

        return Response(data)
    
class EducationListView(generics.ListAPIView):
    queryset = Education.objects.all().order_by('date')
    serializer_class = EducationSerializer


class EducationDetailView(generics.RetrieveAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer


class ApplyToEducationView(APIView):

    def post(self, request, pk):
        user = request.user  # za sada ćemo ovo pojednostaviti

        education_id = pk

        # za demo: uzmi prvog usera ako nema auth
        if not user.is_authenticated:
            return Response(
            {"error": "Unauthorized"},
            status=status.HTTP_401_UNAUTHORIZED
        )

        already_applied = UserEducation.objects.filter(
            user=user,
            education_id=education_id
        ).exists()

        if already_applied:
            return Response(
                {"message": "Već ste prijavljeni na ovu edukaciju"},
                status=status.HTTP_400_BAD_REQUEST
            )

        UserEducation.objects.create(
            user=user,
            education_id=education_id
        )

        return Response(
            {"message": "Uspješno ste prijavljeni"},
            status=status.HTTP_201_CREATED
        )
    

class MyEducationsView(APIView):

    def get(self, request):

        user = request.user

        if not user.is_authenticated:
            return Response(
                {"error": "Unauthorized"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        items = UserEducation.objects.filter(user=user)

        data = []
        for item in items:
            data.append({
                "id": item.education.id,
                "title": item.education.title,
                "date": item.education.date,
                "points": item.education.points,
            })

        return Response(data)