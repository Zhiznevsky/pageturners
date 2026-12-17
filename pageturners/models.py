from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Book(models.Model):
    # cover
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    # check docs
    date_published = models.DateField()
    date_added = models.DateField()
    date_started = models.DateField()
    date_finished = models.DateField()
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
        # add constraints
    )
    description = models.TextField()
    # file
    # category = models.ForeignKey()
    notes = models.TextField()
    # user_id = models.ForeignKey()


class Category(models.Model):
    name = models.CharField(max_length=40)
    # user_id = models.ForeignKey()
