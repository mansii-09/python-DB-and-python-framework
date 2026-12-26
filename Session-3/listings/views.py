
from django.shortcuts import render
from django.http import HttpResponse, Http404

pgs = [
    {'id': 1, 'name': 'Sunrise PG', 'location': 'Ahmedabad', 'rent': 7000},
    {'id': 2, 'name': 'Green View PG', 'location': 'Gandhinagar', 'rent': 8500},
    {'id': 3, 'name': 'Comfort Stay', 'location': 'Surat', 'rent': 6000},
    {'id': 4, 'name': 'Royal PG', 'location': 'Vadodara', 'rent': 9000},
    {'id': 5, 'name': 'Happy Home PG', 'location': 'Rajkot', 'rent': 7500},
    {'id': 6, 'name': 'City Stay PG', 'location': 'Ahmedabad', 'rent': 10000},
]


from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to StayFinder - Find Your Perfect PG!")


def pg_list(request):
    return render(request, 'listings/pg_list.html', {'pgs': pgs})


def pg_detail(request, pk):
    pg = next((item for item in pgs if item['id'] == pk), None)

    if pg is None:
        raise Http404("PG not found")

    return render(request, 'listings/pg_detail.html', {'pg': pg})