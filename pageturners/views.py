from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, request
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from .models import Book, Category
from django.contrib.auth import get_user_model
from django.views.generic.edit import CreateView, UpdateView


class CategoryListView(ListView):
    # TO-DO: 'editable' context
    model = Category
    context_object_name = "categories"
    ordering = ["-name"]
    template_name = "pageturners/bookshelf.html"

    def get_queryset(self):
        queryset = super().get_queryset()
        self.bookshelf_owner_username = self.kwargs.get(
            "username", self.request.user.username
        )
        queryset = queryset.filter(user__username=self.bookshelf_owner_username)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["can_edit"] = (
            self.bookshelf_owner_username == self.request.user.username
        )

        return context


class BookDetailView(DetailView):
    # TO-DO: 'editable' context
    model = Book
    context_object_name = "book"
    template_name = "pageturners/book.html"

    def get_queryset(self):
        queryset = super().get_queryset()

        username = self.kwargs.get("username")
        if username:
            queryset = queryset.filter(user__username=username)
        else:
            queryset = queryset.filter(user=self.request.user)

        return queryset


class BookCreateView(CreateView):
    model = Book
    fields = [
        "title",
        "author",
        "description",
        "file",
        "cover_image",
        "rating",
        "notes",
        "category",
    ]
    template_name = "pageturners/add_book.html"
    success_url = "/"

    # TO-DO: user of the added book is dinamically included


class UserListView(ListView):
    model = get_user_model()
    template_name = "pageturners/browse_bookshelves.html"
    context_object_name = "users"
    ordering = ["-username"]

    def get_queryset(self):
        return (
            super().get_queryset().exclude(id=self.request.user.id)  # pyright: ignore
        )


# class UserSettingsUpdateView(UpdateView):
#     model = UserSettings
#     template_name = "pageturners/settings/html"
#     context_object_name = "settings"
#
#     def get_object(self, queryset=None):
#         return self.model.objects.get(user=self.request.user)
