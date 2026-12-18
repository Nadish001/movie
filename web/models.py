from django.db import models

# Create your models here.
class Genres(models.Model):
    name = models.CharField(max_length=30,primary_key=True)
    des = models.TextField()
    img = models.ImageField(upload_to='genre')
    def __str__(self):
        return self.name



class Movie(models.Model):
    name = models.CharField(max_length=30)
    rating = models.DecimalField(max_digits=3,decimal_places=1)
    des = models.TextField()
    cover_1 = models.ImageField(upload_to='movie_img')
    cover_2 = models.ImageField(upload_to='movie_img',blank=True)
    genre = models.ForeignKey(Genres,on_delete=models.CASCADE) 
    def __str__(self):
        return self.name

