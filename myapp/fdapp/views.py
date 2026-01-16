from django.shortcuts import render



# def home_view(request):
#     return HttpResponse("<h1>Hello, World !</h1>")

# def about_view (request):
#     return HttpResponse("<h1>About Page</h1>")

# def contact_view (request):
#     return HttpResponse("<h1>Contact Page</h1>")

from django.shortcuts import render
from .models import Post
from django.shortcuts import get_object_or_404

def home_view (request) :
    posts = Post.objects.all()
    return render (request, 'fdapp/index.html', {'posts':posts})
    
    
def post_detail_view (request, pk):
    post = get_object_or_404 (Post, pk=pk)
    return render(request, 'fdapp/detail.html', {'post':post})
    # context = {'name': 'Alice', 'posts': [{'title':'First Post'}, {'title':'Second Post'}]}
    # return render (request, 'fdapp/index.html', context)