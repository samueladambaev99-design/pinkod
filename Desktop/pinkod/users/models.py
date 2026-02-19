import random
from django.db import models
from django.contrib.auth import get_user_model
from base.models import TimeStampedModel

User = get_user_model()

class PasswordResetCode(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = str(random.randint(100000, 999999))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.email} - {self.code}"
