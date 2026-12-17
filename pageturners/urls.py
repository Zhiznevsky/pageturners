from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    # path("<book_id:int>", ),
    # path("bookshelves/", ),
    # path("bookshelves/<username:str>", ),
    # path("bookshelves/<username:str>/<book_id:int>", ),
    # path("login", ),
    # path("signup", ),
    # path("passwordreset", ),
    # path("settings", ),
    # path("add_book/<method:str>")
]
