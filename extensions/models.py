from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(verbose_name='تاریخ ایجاد', auto_now_add=True, null=True)
    updated_at = models.DateTimeField(verbose_name='تاریخ ویرایش', auto_now=True, null=True)

    class Meta:
        abstract = True
