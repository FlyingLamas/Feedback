from django import forms
from .models import Review

# class ReviewForm(forms.Form):
#     user_name = forms.CharField(label = "Your name", max_length = 100, error_messages = {
#         "required": "Your name must not be empty!",
#         "max_length": "Enter a name shorter than 100 characters!"
#     })
#     review_text = forms.CharField(label = "Your Feedback", widget = forms.Textarea, max_length = 200)   # widget = forms.Textarea, it is used when we want the input field to render as multi line instead of a standard single line 
#     rating = forms.IntegerField(label = "Your Rating", min_value = 1, max_value = 5)

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        # fields = ["user_name", "review_text", "rating"]
        # We can write which values to display on our webpage, or we can use all as well
        fields = "__all__"      # It is double Underscore
        # We can also use exclude variable, for importing all expcept one swe define in exclude. Like used below.
        # exclude = ["owner_comment"]
        labels = {
            "user_name": "Your Name",
            "review_text": "Your Feedback",
            "rating": "Your Rating"
        }
        # Above labels variable is used to define what we want to display on our webpage. We can do similar for errors as well, as did below.
        error_messages = {
            "user_name": {
                "required": "Your name must not be empty",
                "max_length": "Enter a shorter name",
            }
        }


