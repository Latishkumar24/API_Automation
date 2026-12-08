from datetime import date, timedelta
from uuid import uuid4

def valid_booking_payload():
    today = date.today()
    checkin = today + timedelta(days=30)
    checkout = checkin + timedelta(days=4)
    unique = uuid4().hex[:8]
    return {
        "firstname": f"QA{unique}",
        "lastname": "Automation",
        "totalprice": 450,
        "depositpaid": True,
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": checkout.isoformat()
        },
        "additionalneeds": "Breakfast"
    }
