from django.shortcuts import render
from django.http import HttpResponse
from .models import Topic


# Create your views here.
def index(request):
    topics = Topic.objects.all()
    return HttpResponse(f"Topics count: {topics.count()}")
