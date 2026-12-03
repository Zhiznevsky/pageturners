# Starting
```bash
mkdir <project_folder_name>
uv init --bare --vcs git
uv add django
uv run django-admin startproject config .
uv run manage.py runserver
```

check localhost port 8000 in browser for initial page

# Creating app
```bash
uv run manage.py startapp <app_name>
```
and then register it in config/setting.py::INSTALLED_APPS

# Add urls of app to config

inside <app_name>/urls.py:
```python
from django.urls import path
form . import views

urlpatterns = [
    path("", views.view_func, name="smth"),
]
```

Connect urls of some app to the whole project:
inside config/urls.py:

```python
from djanog.urls import include, path

urlpattens = [
    ...
    path("<app_name or other path>", include("<app_name>.urls")),
]


In 2026, Django developers split into two clear camps: the modern "HTML-over-the-wire" stack (HTMX + Alpine.js + Tailwind CSS)
