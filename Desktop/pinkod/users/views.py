from django.core.mail import send_mail
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from rest_framework import status
from .models import PasswordResetCode

User = get_user_model()


class RequestResetPasswordView(APIView):

    def post(self, request):
        email = request.data.get("email")

        if not email:
            return Response({"error": "Email required"}, status=400)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Invalid email"}, status=400)

        PasswordResetCode.objects.filter(user=user).delete()

        reset_obj = PasswordResetCode.objects.create(user=user)

        send_mail(
            "Password Reset Code",
            f"Your code: {reset_obj.code}",
            None,
            [email]
        )

        return Response({"message": "Code sent"})
    

class SetNewPasswordView(APIView):

    def post(self, request):
        email = request.data.get("email")
        code = request.data.get("code")
        new_password = request.data.get("new_password")

        if not all([email, code, new_password]):
            return Response(
                {"error": "Email, code and new_password required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(email=email)
            reset_obj = PasswordResetCode.objects.get(user=user)
        except User.DoesNotExist:
            return Response({"error": "Invalid email"}, status=400)
        except PasswordResetCode.DoesNotExist:
            return Response({"error": "Code not found"}, status=400)

        if reset_obj.code != code:
            return Response({"error": "Invalid code"}, status=400)

        user.set_password(new_password)
        user.save()

        reset_obj.delete()

        return Response({"message": "Password updated successfully"})
