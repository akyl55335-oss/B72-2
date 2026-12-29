from django.shortcuts import render
from django.http import HttpResponse
from .models import Advertisement


# Все объявления
def all_advertisements(request):
    advertisements = Advertisement.objects.all()

    result = "Все объявления:\n\n"

    for ad in advertisements:
        result += f"""
        Название: {ad.title}
        Описание: {ad.description[:50]}
        Цена: {ad.price} сом
        Дата: {ad.created_at}
        Статус: {'Актуально' if ad.is_active else 'Продано'}

        -------------------------
        """

    return HttpResponse(result)


# Только актуальные объявления
def active_advertisements(request):
    advertisements = Advertisement.objects.filter(is_active=True)

    result = "Актуальные объявления:\n\n"

    for ad in advertisements:
        result += f"""
        Название: {ad.title}
        Цена: {ad.price} сом
        Дата: {ad.created_at}

        -------------------------
        """

    return HttpResponse(result)

# Create your views here.
