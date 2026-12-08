from config.settings import API_USERNAME, API_PASSWORD

class BookingService:
    def __init__(self, client):
        self.client = client

    def create_token(self, username=None, password=None):
        payload = {
            "username": username if username is not None else API_USERNAME,
            "password": password if password is not None else API_PASSWORD
        }
        return self.client.post("/auth", json=payload)

    def create_booking(self, payload):
        return self.client.post("/booking", json=payload)

    def get_booking(self, booking_id):
        return self.client.get(f"/booking/{booking_id}")

    def update_booking(self, booking_id, payload, token):
        return self.client.put(f"/booking/{booking_id}", json=payload,
                               headers={"Cookie": f"token={token}"})

    def partial_update_booking(self, booking_id, payload, token):
        return self.client.patch(f"/booking/{booking_id}", json=payload,
                                 headers={"Cookie": f"token={token}"})

    def delete_booking(self, booking_id, token):
        return self.client.delete(f"/booking/{booking_id}",
                                  headers={"Cookie": f"token={token}"})
