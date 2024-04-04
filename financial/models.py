from django.db import models
from extensions.models import BaseModel
from account.models import User


class Financial(BaseModel):
    user = models.ForeignKey(verbose_name='کاربر', on_delete=models.CASCADE, related_name='user')
    card_number = models.CharField(max_length=19, verbose_name="شماره کارت")

