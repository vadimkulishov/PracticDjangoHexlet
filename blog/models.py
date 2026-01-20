from django.db import models

# Create your models here.
class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название статьи")
    content = models.TextField(verbose_name="Содержание статьи")
    published_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")
