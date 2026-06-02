from django.db import models
from django.utils import timezone

# Create your models here.
class Genre(models.Model):
    name = models.CharField()
    description = models.TextField(max_length=100, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} - {self.description}"

class Director(models.Model):
    name = models.CharField()
    email = models.EmailField(blank=True)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} - {self.email}"

class Movie(models.Model):
    title = models.CharField()
    description = models.TextField()
    release_year = models.IntegerField()
    duration_minutes = models.IntegerField()
    rating = models.DecimalField(blank=True, null=True, max_digits=3, decimal_places=1)
    is_available = models.BooleanField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    director = models.ForeignKey(Director, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} - {self.release_year}"

class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    reviewer_name = models.CharField()
    comment = models.TextField()
    score = models.IntegerField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.movie} - {self.score}"