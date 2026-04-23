from django.shortcuts import render
from wiki.models import Article

# Create your views here.

def home(request):
    return render(request, 'home.html')

def search(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Article.objects.filter(current_revision__title__icontains=query)
    return render(request, 'search.html', {
        'results': results,
        'query': query
    })