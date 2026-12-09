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
