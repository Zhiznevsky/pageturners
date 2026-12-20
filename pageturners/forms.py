from django import forms
from .models import Category, UserSettings


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ("name",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name"].label = False
        self.fields["name"].widget.attrs["placeholder"] = "New Category"


class UserSettingsForm(forms.ModelForm):
    class Meta:
        model = UserSettings
        fields = ("theme",)
