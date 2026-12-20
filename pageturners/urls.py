from django.urls import path

from . import views

urlpatterns = [
    path("", views.CategoryListView.as_view(), name="MyBookshelf"),
    path("<int:pk>/", views.BookDetailView.as_view(), name="MyBook"),
    path("bookshelves/", views.UserListView.as_view(), name="BrowseBookshelves"),
    path(
        "bookshelves/<str:username>/",
        views.CategoryListView.as_view(),
        name="UserBookshelf",
    ),
    path(
        "bookshelves/<str:username>/<int:pk>/",
        views.BookDetailView.as_view(),
        name="UserBook",
    ),
    # path("settings/", views.UserSettingsUpdateView.as_view(), name="Settings"),
    path("add_book/<str:method>/", views.BookCreateView.as_view(), name="AddBook"),
]
