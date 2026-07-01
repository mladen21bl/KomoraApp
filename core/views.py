from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta

from educations.models import UserEducation


class DashboardView(APIView):

    def get(self, request):

        user = request.user

        # ako user nije autentificiran → blokiraj pristup
        if not user.is_authenticated:
            return Response(
                {"detail": "Authentication credentials were not provided."},
                status=401
            )

        # uzmi sve edukacije korisnika
        user_educations = UserEducation.objects.filter(user=user)

        # ukupni bodovi
        total_points = sum(ue.education.points for ue in user_educations)

        # bodovi u tekućoj godini
        current_year = timezone.now().year
        yearly_points = sum(
            ue.education.points
            for ue in user_educations
            if ue.education.date.year == current_year
        )

        # pravilo bodova
        required_points_per_year = 10
        is_valid_by_points = yearly_points >= required_points_per_year
        missing_points = max(0, required_points_per_year - yearly_points)

        # status licence
        today = timezone.now().date()

        if user.license_expiry_date:
            if user.license_expiry_date < today:
                license_status = "expired"
            elif user.license_expiry_date < today + timedelta(days=90):
                license_status = "expiring"
            else:
                license_status = "valid"
        else:
            license_status = "unknown"

        return Response({
            "user": user.username,
            "license_number": user.license_number,
            "total_points": total_points,
            "yearly_points": yearly_points,
            "required_points_per_year": required_points_per_year,
            "missing_points_this_year": missing_points,
            "valid_by_points": is_valid_by_points,
            "license_status": license_status,
            "license_expiry_date": user.license_expiry_date,
        })