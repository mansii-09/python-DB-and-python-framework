from django.shortcuts import HttpResponse


# Create your views here.

pgs = [
    {'name': 'Sunrise PG', 'area': 'Vastrapur', 'monthly_rent': 5000},
    {'name': 'Comfort PG', 'area': 'Navrangpura', 'monthly_rent': 7000},
    {'name': 'Green View PG', 'area': 'Satellite', 'monthly_rent': 9000},
    {'name': 'Royal PG', 'area': 'Bodakdev', 'monthly_rent': 12000},
    {'name': 'Happy Stay PG', 'area': 'Thaltej', 'monthly_rent': 4000},
    {'name': 'Dream Home PG', 'area': 'Prahlad Nagar', 'monthly_rent': 10000},
]

def home(request):
    return HttpResponse("<h1>stayFinder</h1><p>Find your perfect PG at the perfect price!</p>")

def pg_list(request):
    html = "<h1>Available PGs</h1><ul>"


    for pg in pgs:
        html += f"""
        <li>
            {pg['name']} -
            {pg['area']} -
            ₹{pg['monthly_rent']}
        </li>
        """

    html += "</ul>"

    return HttpResponse(html)

def pg_detail(request, pg_id):

    if pg_id < 1 or pg_id > len(pgs):
        return HttpResponse('PG not found', status=404)

    pg = pgs[pg_id - 1]

    html = f"""
    <h1>PG Details</h1>
    <h2>{pg['name']}</h2>
    <p>Area:{pg['area']}</p>
    <p>Monthly Rent: ₹{pg['monthly_rent']}</p>
    """

    return HttpResponse(html)