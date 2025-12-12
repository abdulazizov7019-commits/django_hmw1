from django.shortcuts import render

# Create your views here.



from django.shortcuts import render, get_object_or_404
from .models import Kategoriya, Yangilik


def kategoriyalar_list(request):
    kategoriyalar = Kategoriya.objects.all()

    context = {
        'kategoriyalar': kategoriyalar,
        'sahifa_sarlavhasi': "Yangiliklar Kategoriyalari",
    }
    return render(request, 'news/kategoriyalar_list.html', context)

def yangiliklar_list(request, kategoriya_slug):
    kategoriya = get_object_or_404(Kategoriya, slug=kategoriya_slug)

    yangiliklar = Yangilik.objects.filter(kategoriya=kategoriya)

    context = {
        'kategoriya': kategoriya,
        'yangiliklar': yangiliklar,
        'sahifa_sarlavhasi': f"{kategoriya.nomi} Yangiliklari",
    }
    return render(request, 'news/yangiliklar_list.html', context)

def yangilik_detail(request, kategoriya_slug, yangilik_slug):
    yangilik = get_object_or_404(Yangilik,
                                 slug=yangilik_slug,
                                 kategoriya__slug=kategoriya_slug)

    context = {
        'yangilik': yangilik,
        'sahifa_sarlavhasi': yangilik.sarlavha,
    }
    return render(request, 'news/yangilik_detail.html', context)