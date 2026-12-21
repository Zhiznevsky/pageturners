# Start (09.12.2026)
The basis for the project was created more recently, but the real work starts
today. I've read introductory tutorial for Django. Now I'll slowly create 
pageturners

What do I need to start with. Models

### What models to create
- User
    - id
    - username
- Book
    - id
    - title
    - author
    - file
    - cover_image
    - date_added
    - date_started
    - date_finished
    - date_published
    - rating
    - notes
    - 
- Category
    - id
    - name

Register models in admin and create some.

#### Tests
Do I need model tests? I don't know what to test. I can create them to just
brainsorm edge cases. But Django's models should be reliable, so there is
kind of nothing to test.

### URLconf and basic views
I know the layout of the urls for the project. So I can safely create urlconf
with some basic views to just check weather it all work as intented

#### Tests
For tests... well think of the data that goes into url and make up some edge
cases. Test for status codes and data that user must be seeing

### Additional tasks that I discovered along the way
- [ ] Rating is constrained to 1 - 10. In the models I've added validators, but
for db level constraintes I need to add constraintes somehow.
- [ ] Check validation for files being what they supposed to be

### Thoughts
#### Working with dates and datetimes
I learned that you you should use
django.utils.timezone. When you want date(time) field to automatically be set
to now use ```DateTimeField(auto_now_add=True)```.
To make date(time) field optional use blank=True(for forms) and null=True

#### How to set up file fields
In the Book model there are cover_image and file fileds. These are FileFields.
Well cover_image is ImageField but it is the same as FileField. Though for
ImageField you need to install Pillow.

I will use default storage that stores files in the system storage.
1. Set up locations for uploading and accessing files:
```python
MEDIA_ROOT = BASE_DIR / "uploads"
MEDIA_URL = "/uploads"
```
In the File(Image)Field set upload_to="some_path/". The result will be that
file is stored at MEDIA_ROOT/some_path/filename
 

## Working with user models
### Default User model
I'll start with the default user model. To use it I point my ForeignKey field
to the settings.AUTH_USER_MODEL.

# 18.12.2026
- [x] Create basic working views that capture variable parts of the link
- [x] Render all the data as text
- [x] Add auth views(login, logout, passwordreset)

--------
Additional:
- [x] add context or something that user who is accessing someone else's book
or bookshelf cannot edit them.
- [ ] Include user field to the added book dinamically

#### Tests
- User's book is reachable
- Another user's book is unreachable (404)
- Non-existing book is 404
- with username your book is unreachable(404)
- with username that person's book is reachable
- with username noon existing book is 404


After creating almost all the views I came to the concluson that I should follow
django's conventions in naming:
Class based views -- <Model><Action>View
template names -- stick to the defaults of the generic view classes

## MyBookshelfView
I used django's generic ListView.

For ListView you need to initialize:
- model
- context_object_name
- template_name
- get_queryset() (super().get_queryset() return all model objects)

I need to pull only books of the logged in user, so I filter the default
queryset (super().get_queryset()) by user filed:
```python
return super().get_queryset().filter(user=self.request.user)
```

## UserBookshelfView
Uses the same view class as MyBookshelfView. How to differentiate between two
displays based on the presense of the argument in the url?
check self.kwargs["name_of_the_arg"]. In my case if there is no
self.kwargs["username"] then I'm accessing my bookshelf, so i get queryset of
my books. If there is "username" in kwargs then i filter books by that username.

## BookView
Here I use generic DetailView. I need to initialize:
- model
- template_name
- context_object_name
- get_object

In get object I use get_object_or_404

## BrowseBookshelves
Here I need to display users without the one that is accessing this page.
Filtering is interesting:
```python
super().get_queryset().exclude(id=self.request.user.id)
```

## AddBookView
Here I use CreateView. It needs:
- model
- fields -- they will be displayed in the form
- template_name
- 

# 19.12.2026
All the views are loading. Not all information is shown and not all
functionallity is working. But that was the goal. The beginning. Now...

I need to study and implement the basic layouot of every page in html. Only then
I'll be able to style them. I also have tests not ready. Well, there is no 
functionallity to test yet. I've only implemented working urls.

TO-DO:
- [x] Basic html structure for BASE page
- [x] Basic html structure on top of BASE page for every other page
    - [x] login
    - [x] signup
            Create a better substitute for UserCreationForm
    - [x] MyBookshelfView
    - [x] MyBook
    - [x] BrowseBookshelves
    - [x] UserBookshelf
    - [x] UserBook
        Right now it is the same as MyBook cause there is no EditBook view
    - [x] passwordchange
    - [x] password_change_done
    - [x] password_reset
    - [x] password_reset_done
    - [x] reset/done
    - [x] add book
        Right now both methods lead to the same experience.
    
-------------------------
- [ ] constraint that book must have a category of the user that book belongs to
- [ ] MyBook view should be an UpdateView
- [x] MyBookshelfView dinamic url to AddBookView

### BASE page (base.html) is pretty simple. Basic html structure with blocks 'title',
'header', 'home_link', 'navigation', 'content' and 'footer'.

Other templates mainly extend the base's content.

Create variables using {% with var=something %} /use it\  {% endwith %}

For images and files use src/href="{{ obj.file.url }}"

### Password change
Here your template has *form* variable. use it inside <form method="post"> with
<button type="submit">. On success it'll route you to the password_change_done

### Password reset
Using all this default regitsration logic you need to know the names of the
templates to create and then just insert the form. Nothing hard

### Customization of UserCreationForm
I needed to have an email when signing up, so I customized default
UserCreationForm. For that you need to subclass it initialize email field
and add fields to display in Meta subclass. For retaining defaults you also
need to subclass UserChangeForm.Meta by your Meta subclass. And inside Meta
initialize model = YourUserModel:

```python
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.contrib.auth import get_user_model
from django import forms

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserChangeForm.Meta):
        model = get_user_model()
        fields = ("username", "email")
```

To change help_text of fields of inherited model change __init__:
```python
class CustomForm(SomeForm):
...
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].help_text = None
        self.fields["password2"].help_text = None
        self.fields["username"].help_text = None
```

### How to reference User model?
In models.py: settings.AUTH_USER_MODEL
In views, forms, tests, etc.: get_user_model()


# 21.12.2026
- [ ] Logged out logic
    - [ ] login
    - [ ] signup
            Create a better substitute for UserCreationForm
    - [x] MyBookshelfView
    - [x] MyBook
    - [x] BrowseBookshelves
    - [x] UserBookshelf
    - [x] UserBook
    - [x] passwordchange
    - [x] password_change_done
    - [x] password_reset
    - [x] password_reset_done
    - [x] reset/done
    - [x] add book
- [x] logged in logic
- [x] log out logic
- [x] addbook needs to know category where book is being added
- [x] add user_id to the CategoryForm silently
--------------------------------------------
- [ ] settings through the session
- [ ] settings do not expire with the login info
- [ ] 404 page with the link home
- [ ] add_book with non-existing category

### LoginRequiredMixin
Must be first in inheritance. Set settings.LOGIN_URL or self.login_url per view.
Leave the default ("next") or set settings.REDIRECT_FIELD_NAME or
self.redirect_filed_name per view. Set self.permission_denied_message with 
self.raise_exception for the view to raise exception with that message when
permission to that view is denied.


### Silently add user to the CategoryForm
#### Wrong approach
inside CategoryForm: fields = ("user", "name",) but hide the user field with
HiddenInput widget and disable it.
```python
class CategoryForm(ModelForm):
    class Meta
        model = Form
        fields = ("user", "name",)
        widgets={"user"=forms.HiddenInput(),}
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["user"].disabled = True
```

#### Right approach
