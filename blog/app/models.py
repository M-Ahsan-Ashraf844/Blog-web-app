from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Post(models.Model):
    textarea = models.TextField(max_length=1000)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    img = models.ImageField(upload_to='postimg/')
    date = models.DateField(auto_now_add=True)
