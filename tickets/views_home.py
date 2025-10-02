import requests
from django.shortcuts import render

def home_view(request):
    url = request.build_absolute_uri("/api/tickets/user2")

    response = requests.get(url)

    tickets = []
    if response.status_code == 200:
        tickets = response.json()
        tickets = sorted(tickets, key=lambda x: x["id"])
        

    return render(request, "tickets/home.html", {"tickets": tickets})