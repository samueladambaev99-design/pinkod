from django.urls import path
from .views import RequestResetPasswordView, SetNewPasswordView

urlpatterns = [
    path('request-reset/', RequestResetPasswordView.as_view()),
    path('set-new-password/', SetNewPasswordView.as_view()),
]
