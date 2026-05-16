# Note: Django is a full web framework. This file represents the core Architecture (Models & Views) of the App.
from django.db import models
from django.shortcuts import render, get_object_or_404

# 1. Database Model representing a Wiki Page
class WikiPage(models.Model):
    title = models.CharField(max_length=200, unique=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# 2. View controller to render a single Wiki Page Article
def wiki_detail_view(request, title):
    # Fetch article by title from SQLite database or return 404 error
    page = get_object_or_404(WikiPage, title=title)
    return render(request, 'wiki/page.html', {'page': page})

# 3. View controller to display all available articles on Home Page
def wiki_home_view(request):
    all_pages = WikiPage.objects.all()
    print("Project 06: Wiki Clone Web Application Core Models/Views Loaded!")
    print("---------------------------------------------------------------")
    print(f"Database Fetch Hook Configured. Found {all_pages.count()} dynamic wiki links.")
    return render(request, 'wiki/home.html', {'pages': all_pages})
  
