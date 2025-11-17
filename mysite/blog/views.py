from django.shortcuts import render
from .models import Post
from django.views import generic
# Create your views here.

class PostList(generic.ListView): #Preparazione FrontEnd con annessi file di collegamento 
    queryset= Post.objects.filter(status=1).order_by('created_on')
    template_name = 'blog/index.html'

    #impaginazione 

    paginate_by=3

class PostDetail(generic.DetailView):
    model=Post
    template_name = 'blog/post_detail.html'
