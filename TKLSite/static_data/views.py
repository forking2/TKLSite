from django.shortcuts import render, get_object_or_404

from .models import News, Staff

def techers_list(request):
    teachers = Staff.objects.all()
    return render(request, "techers.html", {"teachers": teachers})

def news_list(request):
    news_list = News.objects.all()
    return render(request, "news.html", {"news_list": news_list})

def news_datails(request):
    news_item = get_object_or_404(News, pk = 1)
    return render(request, "news.html", {"news_item": news_item})

