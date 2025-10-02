import requests
from django.shortcuts import render, redirect
from users.views_auth import get_valid_access_token

def ticket_purchase_view(request, ticket_id):
    if not request.session.get("access"):
        return redirect("login")
    
    if request.method == "POST":
        payment_code = request.POST.get("payment_code")

        url = request.build_absolute_uri("/api/payment/customer")
        access = request.session.get("access")

        response = requests.post(
            url=url,
            headers={"Authorization": f"Bearer {access}"},
            data={
                "ticket": ticket_id,
                "payment_code": payment_code
            }
        )
        if response.status_code == 401:
            new_access = get_valid_access_token(request)
            if new_access:
                response = requests.post(
                    url=url,
                    headers={"Authorization": f"Bearer {new_access}"},
                    data={
                        "ticket": ticket_id,
                        "payment_code": payment_code
                    }
                )
            else:
                return redirect("login")


        if response.status_code in (200, 201):
            return render(request, "tickets/payment_success.html")
        else:
            return render(request, "tickets/ticket_purchase.html", {
                "error": "Tolovda xatolik!",
                "ticket_id": ticket_id
            })
        
    return render(request, "tickets/ticket_purchase.html", {
        "ticket_id": ticket_id
    })