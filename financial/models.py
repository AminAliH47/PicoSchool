from django.db import models
from account.models import User


class Financial(models.Model):
    user = models.ForeignKey(verbose_name='کاربر', on_delete=models.CASCADE, related_name='user')
    card_number = models.CharField(max_length=19, verbose_name="شماره کارت")

