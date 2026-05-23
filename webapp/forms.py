from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from django import forms


class UserSignUpForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Email Address"}
        ),
    )
    first_name = forms.CharField(
        required=True,
        max_length=30,
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "First Name"}
        ),
    )
    last_name = forms.CharField(
        required=True,
        max_length=30,
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Last Name"}
        ),
    )

    # custom fields:* this is a rule in dj which field we show in our model form  FROM MODEL CLASS, yani dj k model form sy ham kon kon c fields is form main dikhana chahty han.

    class Meta:
        Model = User
        # if you want2include all user fields use below
        # fields=’___all__’
        # but we use our req fields
        fields = (
            "username",
            "firstname",
            "lastname",
            "email",
            "password1",
            "password2",
        )

    def __init__(self, *args, **kwargs):
        super(UserSignUpForm, self).__init__(*args, **kwargs)
        self.fields["username"].widget.attrs["class"] = "form-control"
        self.fields["username"].widget.attrs["placeholder"] = "User Name:"

        self.fields["password1"].widget.attrs["class"] = "form-control"
        self.fields["password1"].widget.attrs["placeholder"] = "Password"

        self.fields["password2"].widget.attrs["class"] = " form-control"
        self.fields["password2"].widget.attrs["placeholder"] = "confirm-password"
