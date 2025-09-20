from django.db import models

# Create your models here.
class Hall(models.Model):
    name = models.TextField(max_length=100)
    rows = models.IntegerField()
    seats_per_row = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.rows} * {self.seats_per_row})"
    
class Movie(models.Model):
    title = models.CharField(max_length=100)
    Description = models.TextField(max_length=1000)
    duration = models.DurationField()
    release_date = models.DateField()
    age_limit = models.IntegerField()
    genre = models.TextField(max_length=100)
    poster_url = models.TextField(max_length=50)

    def __str__(self):
        return f"{self.title}"

class Session(models.Model):
    movie = models.ForeignKey(
        "Movie",
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    hall = models.ForeignKey(
        "Hall",
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    start_time = models.DateTimeField()
    bace_price = models.DecimalField(
        max_digits=10, decimal_places=2
    )
    is_activate = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.movie.title} - {self.hall.name} - {self.start_time}"
    
