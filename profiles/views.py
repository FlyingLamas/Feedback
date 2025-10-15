from django.shortcuts import render
from django.views import View
from django.http import HttpResponseRedirect
from django.views.generic import ListView

from .forms import ProfileForm
from .models import UserProfile
from django.views.generic.edit import CreateView

# Create your views here.

# This is the helper function for saving it.
# def store_file(file):
#     with open("temp/image.jpg", "wb+") as dest:     # dest is for destination
#         for chunk in file.chunks():
#             dest.write(chunk)
# This function is no longer needed since it was manually write the file anywhere, thus it can be deleted.


class CreateProfileView(CreateView):
    template_name = "profile/create_profile.html"
    model = UserProfile
    fields = "__all__"
    success_url = "/profiles"


# The following class is not needed anymore after creating createprofileview class with create view.
# class CreateProfileView(View):
#     def get(self, request):
#         form = ProfileForm()
#         return render(request, "profiles/create_profile.html", {
#             "form": form
#         })


#     def post(self, request):
#         submitted_form = ProfileForm(request.POST, request.FILES)

#         if submitted_form.is_valid:
#             profile = UserProfile(image = request.FILES["user_image"])
#             # Here image refers to the image variable used in models.py file inside UserProfile class
#             # And user_image refers to ProfileForm class variable of user_image.
#             profile.save()
#             # store_file(request.FILES["image"])    # This is not required anymore
#             return HttpResponseRedirect("/profiles")
        
#         return render(request, "profiles/create_profile.html", {
#             "form": submitted_form
#         })
    

class ProfilesView(ListView):
    model = UserProfile
    template_name = "profiles/user_profiles.html"
    context_object_name = "profiles"
    

