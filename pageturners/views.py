from django.shortcuts import render
from django.http import HttpResponse, request
from django.views.generic.list import ListView
from .models import Book


class BookshelfView(ListView):
    model = Book
    context_object_name = "books"
    ordering = ["-date_added"]
    template_name = "pageturners/bookshelf.html"

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)
