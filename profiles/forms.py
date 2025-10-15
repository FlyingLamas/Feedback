from django import forms

# class ProfileForm(forms.Form):
#     user_image = forms.FileField()  # FileField is used to store the files by specifying the path where to store it.
    

class ProfileForm(forms.Form):
    user_image = forms.ImageField()


