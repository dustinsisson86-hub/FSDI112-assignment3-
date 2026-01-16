from django.views.generic import (
    ListView,
    DetailView,
)
from .models import Post
# Create your views here.
class PostListView(ListView):# returns a list of objects


    #post list view is going to return a list of posts

    # template name is where to find the template for a specific html file
    template_name = "posts/list.html"

# model is going to be from which table to retrieve the data
    model = Post

# context_object_name allow us to modify the name on how we call it in the html
    context_object_name = "posts"

