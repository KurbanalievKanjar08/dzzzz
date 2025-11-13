from django.db import models

# Create your models here.

class Settings(models.Model):
    name_site = models.CharField(max_length=100, verbose_name="Название сайта")
    description_site = models.TextField(verbose_name="Описание сайта")
    logo_site = models.ImageField(upload_to='logo/', verbose_name="Логотип сайта")
    number_site = models.CharField(max_length=20, verbose_name="Номер телефона")
    email_site = models.EmailField(verbose_name="Электронная почта")
    locate = models.CharField(max_length=200, verbose_name="Адрес")

    def __str__(self):
        return self.name_site

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"
