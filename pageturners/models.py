from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.conf import settings


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="books/", blank=True, null=True)
    cover_image = models.ImageField(upload_to="covers/", blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)
    date_started = models.DateTimeField(blank=True, null=True)
    date_finished = models.DateTimeField(blank=True, null=True)
    date_published = models.DateField(blank=True, null=True)
    rating = models.PositiveSmallIntegerField(
        blank=True,
        null=True,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        # add constraints
    )
    notes = models.TextField(blank=True)
    category = models.ForeignKey(
        "Category",
        on_delete=models.CASCADE,
        related_name="books",
        related_query_name="book",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="books",
        related_query_name="book",
    )


class Category(models.Model):
    name = models.CharField(max_length=40)
    # books (book in queries) -- points through a ForeignKey
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="category",
        related_query_name="categories",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "name"],
                name="unique_category_per_user",
                violation_error_message="You already have category with this name",
            ),
        ]


class UserSettings(models.Model):
    class Theme(models.TextChoices):
        LIGHT = "LI", "Light"
        DARK = "DA", "Dark"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="settings"
    )
    theme = models.CharField(max_length=2, choices=Theme.choices, default=Theme.LIGHT)
