from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, request
from django.urls import reverse, reverse_lazy
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView

from pageturners.forms import CategoryForm, UserSettingsForm
from .models import Book, Category, UserSettings
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView, FormMixin, UpdateView


class CategoryListView(LoginRequiredMixin, FormMixin, ListView):
    # TO-DO: 'editable' context

    model = Category
    context_object_name = "categories"
    ordering = ["-name"]
    form_class = CategoryForm
    success_url = reverse_lazy("MyBookshelf")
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

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["instance"] = Category(user=self.request.user)
        return kwargs

    def post(self, request, *args, **kwargs):
        self.object_list = self.get_queryset()

        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        return self.form_invalid(form)

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class BookDetailView(LoginRequiredMixin, DetailView):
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


class BookCreateView(LoginRequiredMixin, CreateView):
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


class UserListView(LoginRequiredMixin, ListView):
    model = get_user_model()
    template_name = "pageturners/browse_bookshelves.html"
    context_object_name = "users"
    ordering = ["-username"]

    def get_queryset(self):
        return (
            super().get_queryset().exclude(id=self.request.user.id)  # pyright: ignore
        )


class UserSettingsUpdateView(UpdateView):
    model = UserSettings
    template_name = "pageturners/settings.html"
    context_object_name = "settings"
    form_class = UserSettingsForm

    def get_object(self, queryset=None):
        return self.model.objects.get(user=self.request.user)

    def get_success_url(self):
        return self.request.path
