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
- [ ] Create basic working views that capture variable parts of the link
- [ ] Render all the data as text
- [ ] Add auth views(login, logout, passwordreset)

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

