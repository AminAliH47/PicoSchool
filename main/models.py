from django.db import models
from extensions.models import BaseModel


class SiteSetting(BaseModel):
    COLOR_THEME = (
        ("green", "سبز"),
        ("orange", "نارنجی"),
        ("yellow", "زرد"),
    )
    MENU_THEME = (
        ('waterfall', 'منو آبشاری'),
        ("four_rooms", "منو چارخونه ای"),
    )

    # Fields
    school_name = models.CharField(max_length=20, verbose_name="نام مدرسه",)
    school_logo = models.ImageField(upload_to="main/school_logo/", verbose_name="لوگو مدرسه",)
    site_color = models.CharField(max_length=10, choices=COLOR_THEME, default="green", verbose_name="رنگ سایت",)
    site_menu_theme = models.CharField(max_length=15, choices=MENU_THEME, default="waterfall", verbose_name="تم منو سایت",)
    favicon = models.ImageField(upload_to="main/school_logo/", verbose_name="فاآیکون", null=True, blank=True,)
    is_active = models.BooleanField(default=True, null=False)

    # Metadata
    class Meta:
        verbose_name = 'تنظیمات سایت'
        verbose_name_plural = '01. تنظیمات سایت'

    # Methods
    def __str__(self):
        return self.school_name


class FooterLinkBox(BaseModel):
    # Fields
    title = models.CharField(max_length=200, verbose_name='عنوان')

    # Metadata
    class Meta:
        verbose_name = 'دسته بندی لینک فوتر'
        verbose_name_plural = 'دسته بندی لینک های فوتر'

    # Methods
    def __str__(self):
        return self.title


class FooterLink(BaseModel):
    # Fields
    title = models.CharField(max_length=200, verbose_name='عنوان')
    url = models.URLField(max_length=60, verbose_name='لینک', null=True, blank=True)
    footer_link_box = models.ForeignKey(to=FooterLinkBox, on_delete=models.CASCADE, verbose_name='دسته بندی')

    # Methods
    class Meta:
        verbose_name = 'لینک فوتر'
        verbose_name_plural = 'لینک های فوتر'

    # Methods
    def __str__(self):
        return self.title


class Slider(BaseModel):
    # Fields
    title = models.CharField(max_length=200, verbose_name='عنوان')
    url = models.URLField(verbose_name='لینک')
    url_title = models.CharField(max_length=200, verbose_name='عنوان لینک')
    image = models.ImageField(upload_to='images/site/sliders', verbose_name='تصویر اسلایدر')
    is_active = models.BooleanField(default=True, null=False)

    # Methods
    class Meta:
        verbose_name = 'اسلایدر'
        verbose_name_plural = 'اسلایدرها'

    # Methods
    def __str__(self):
        return self.title


