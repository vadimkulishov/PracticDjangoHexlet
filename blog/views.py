from django.shortcuts import render, redirect
from .models import Article
from .forms import ArticleForm

def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('article_create')
    else:
        form = ArticleForm()

    articles = Article.objects.order_by('-published_at')

    return render(request, 'blog/article_form.html', {
        'form': form,
        'articles': articles
    })
