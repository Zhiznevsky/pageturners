from django.urls import path

from . import views

urlpatterns = [
    path("", views.BookshelfView.as_view(), name="MyBookshelf"),
    # path("<book_id:int>/", views.BookView.as_view(), name="MyBook"),
    # path("bookshelves/", view.BrowseBookshelves.as_view(), name="BrowseBookshelves"),
    # path("bookshelves/<username:str>/", BookshelfView.as_view(), name="UserBookshelf),
    # path("bookshelves/<username:str>/<book_id:int>/", views.BookView.as_view(), name="UserBook"),
    # path("login/", views.LoginView.as_view(), name="Login"),
    # path("signup/", views.SignUpView.as_view(), name="SignUp"),
    # path("passwordreset/", views.PasswordResetView.as_view(), name="PasswordReset),
    # path("settings/", views.SettingsView.as_view(), name="Settings"),
    # path("add_book/<method:str>/", views.AddBookView.as_view(), name="AddBook")
]
