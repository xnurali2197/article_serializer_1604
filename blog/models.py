from django.db import models
from django.contrib.auth.models import User


class Kategoriya(models.Model):
    nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.nomi or ''


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    kategoriya = models.ForeignKey(Kategoriya, on_delete=models.CASCADE, related_name='articles')
    muallif = models.ForeignKey(User, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title