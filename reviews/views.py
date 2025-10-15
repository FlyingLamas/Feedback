from django.shortcuts import render
from django.http import HttpResponseRedirect
from .forms import ReviewForm
from .models import Review
from django.views import View

# The following import is focussed on allowing us to build view classes that render templates. 
from django.views.generic.base import TemplateView

# This import is used specially to display list of data
from django.views.generic import ListView

# For Detail View
from django.views.generic import DetailView

# To help us with building class based views that deal with forms
from django.views.generic.edit import FormView

# To automatically save data we can use create view instead of form view.
from django.views.generic.edit import CreateView

# Create your views here.

# class ReviewView(View):
#     def get(self, request):
#         form = ReviewForm(request.POST)
#         return render(request, "reviews/review.html", {
#         "form": form
#         })

#     def post(self, request):
#         form = ReviewForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return HttpResponseRedirect("/thank-you")
        
#         return render(request, "reviews/review.html", {
#         "form": form
#         })
    

# # Initially above class was used, now we use formview below for same class
# class ReviewView(FormView):
#     # This form class lets django know which form class should be used for rendering the form for providing the form to the template and validating the input data
#     form_class = ReviewForm
#     template_name = "reviews/review.html"
#     success_url = "/thank-you"

#     # This method is defined because we want to tell django what to do with the information submitted
#     def form_valid(self, form):
#         form.save()
#         return super().form_valid(form)

# We use create view instead of form view above, 
class ReviewView(CreateView):
    # form_class = ReviewForm
    # Here in this class because of create view we dont require form class.
    model = Review
    form_class = ReviewForm
    template_name = "reviews/review.html"
    success_url = "/thank-you"


# The following review function is not needed anymore. As new class and methods are defined above.
# def review(request):
#     if request.method == "POST":
#         existing_data = Review.objects.get(pk = 1)
#         # this existing data variable is used to update the existing entry in the database. And it is equally simple, when using ModelForm, as it is to enter a new data piece.
#         form = ReviewForm(request.POST)

#         if form.is_valid():
#             # review = Review(
#             #     user_name = form.cleaned_data["user_name"],
#             #     review_text = form.cleaned_data["review_text"],
#             #     rating = form.cleaned_data["rating"])
#             # review.save()
#             form.save()
#             return HttpResponseRedirect("/thank-you")

#     else:
#         form  = ReviewForm()

#     return render(request, "reviews/review.html", {
#         "form": form    # The second form is the form we defined just above. First form is just a key, which we can name anything.
#     })


# This was commented out to use import of template view
# class ThankYouView(View):
#     def get(self, request):
#         return render(request, "reviews/thank_you.html")


# When we use template view, we dont use get method here anymore.
class ThankYouView(TemplateView):
    template_name = "reviews/thank_you.html"
    # Here template name is used to define the path to the specific template file

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context["message"] = "This works!"
        return context
    

# This following class is defined to get access to all the reviews
# Initially this line was used later it was changed to following class based on list view
# class ReviewsListView(TemplateView):      
# 
    # template_name = "reviews/review_list.html"

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     reviews = Review.objects.all()
    #     context["reviews"] = reviews
    #     return context
    

class ReviewsListView(ListView):
    template_name = "reviews/review_list.html"
    model  = Review     # Don't instantiate the class just point at it.
    context_object_name = "reviews"


# # This is new class for single review html file
# class SingleReviewView(TemplateView):
#     template_name = "reviews/single_review.html"

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         review_id = kwargs["id"]
#         selected_review = Review.objects.get(pk = review_id)
#         context["review"] = selected_review
#         return context    
# The above class is now replaced by same name but for detailview

class SingleReviewView(DetailView):
    template_name = "reviews/single_review.html"
    model = Review

    # This following section was added in Video 182 named - Using session data
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        loaded_review = self.object
        request = self.request
        # favorite_id = request.session["favorite_review"]
        favorite_id = request.session.get("favorite_review")
        # This second approach is used because it is safer if favorite review does not exist.
        context["is_favorite"] = favorite_id == str(loaded_review.id)
        return context


class AddFavoriteView(View):
    def post(self, request):
        review_id = request.POST["review_id"]
        # fav_review = Review.objects.get(pk = review_id)
        # The above line was deleted since it caused TypeError. Object of type Review is not JSON serializable.
        request.session["favorite_review"] = review_id
        return HttpResponseRedirect("/reviews/" + review_id)


