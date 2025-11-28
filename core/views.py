import logging
import requests

from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Article
from .serializers import ArticleSerializer

@api_view(["GET"])
def articles_list(request):
    articles = Article.objects.all()
    serializer = ArticleSerializer(articles, many=True)
    return Response(serializer.data)

@api_view(["POST"])
def calc_sum(request):
    numbers = request.data.get("numbers")

    rust_response = requests.post(
        "http://127.0.0.1:9000/sum",
        json={"numbers": numbers}
    )

    return Response(rust_response.json())

logger = logging.getLogger(__name__)

def home(request):
    print(">>> (print) home view reached")
    logger.info(">>> (logger) home view reached. Path: %s", request.path)
    logger.debug("Request headers: %s", dict(request.headers))
    # طباعة بسيطة للتيرمنال
    print(">>> render home template")
    context = {"now": timezone.now()}
    return render(request, "core/home.html", context)
