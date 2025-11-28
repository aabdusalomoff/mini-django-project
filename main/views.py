from django.shortcuts import render, get_object_or_404, redirect

from .models import Category, House


def home_view(request):
    
    houses = House.objects.all()

    data = {
        "houses":houses,
        'title':"Villa Agency - Home page",
    }

    return render(request,'main/index.html',data)

def house_detail_view(request, pk):
    house = get_object_or_404(House, pk=pk)

    return render(request, "main/property-details.html",{"house":house, 'title':'Villa Agency - House detail page'})

def product_list_view(request):
    categories = Category.objects.all()
    houses = House.objects.all()

    category = request.GET.get("category")

    if category:
        houses = houses.filter(category__name=category) 

    data = {
        "categories": categories,
        'houses': houses,
        'title':"Villa Agency - Houses list page"
    }

    return render(request, "main/properties.html", data)

def contact_view(request):

    return render(request,'main/contact.html')