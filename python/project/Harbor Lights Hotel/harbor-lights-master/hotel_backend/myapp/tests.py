from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Room, Booking, Food, Order


def day(n):
    return date.today() + timedelta(days=n)


class BaseCase(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", "a@x.com", "pass1234")
        self.bob = User.objects.create_user("bob", "b@x.com", "pass1234")
        self.admin = User.objects.create_user("boss", "c@x.com", "pass1234", is_staff=True)
        self.room = Room.objects.create(room_number="101", room_type="Deluxe", price=100, image="room-1.jpg")
        self.pizza = Food.objects.create(name="Pizza", price=Decimal("10.50"), image="menu-1.jpg")
        self.soup = Food.objects.create(name="Soup", price=Decimal("4.00"), is_available=False)

    def login(self, username):
        r = self.client.post("/api/login/", {"username": username, "password": "pass1234"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION="Bearer " + r.data["access"])

    def book(self, c_in, c_out, room=None):
        return self.client.post("/api/bookings/", {
            "guest_name": "Alice", "guest_email": "a@x.com",
            "room": str((room or self.room).id),
            "check_in": str(day(c_in)), "check_out": str(day(c_out)), "guests": 2,
        }, format="json")


class AuthTests(BaseCase):
    def test_register_and_login(self):
        r = self.client.post("/api/register/", {"username": "new", "password": "secret1", "email": "n@x.com"}, format="json")
        self.assertEqual(r.status_code, 201)
        r = self.client.post("/api/login/", {"username": "new", "password": "secret1"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertIn("access", r.data)
        self.assertIn("refresh", r.data)

    def test_duplicate_username_and_bad_login(self):
        r = self.client.post("/api/register/", {"username": "alice", "password": "secret1"}, format="json")
        self.assertEqual(r.status_code, 400)
        r = self.client.post("/api/login/", {"username": "alice", "password": "wrong"}, format="json")
        self.assertEqual(r.status_code, 401)

    def test_refresh_token(self):
        r = self.client.post("/api/login/", {"username": "alice", "password": "pass1234"}, format="json")
        r = self.client.post("/api/token/refresh/", {"refresh": r.data["refresh"]}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertIn("access", r.data)


class RoomFoodTests(BaseCase):
    def test_public_get(self):
        self.assertEqual(self.client.get("/api/rooms/").status_code, 200)
        self.assertEqual(self.client.get(f"/api/rooms/{self.room.id}/").status_code, 200)
        self.assertEqual(self.client.get("/api/foods/").status_code, 200)
        self.assertEqual(self.client.get(f"/api/foods/{self.pizza.id}/").status_code, 200)

    def test_write_needs_admin(self):
        body = {"room_number": "202", "room_type": "Suite", "price": "150.00"}
        self.assertEqual(self.client.post("/api/rooms/", body, format="json").status_code, 401)
        self.login("alice")
        self.assertEqual(self.client.post("/api/rooms/", body, format="json").status_code, 403)
        self.assertEqual(self.client.delete(f"/api/rooms/{self.room.id}/").status_code, 403)
        self.assertEqual(self.client.delete(f"/api/foods/{self.pizza.id}/").status_code, 403)
        self.login("boss")
        self.assertEqual(self.client.post("/api/rooms/", body, format="json").status_code, 201)
        self.assertEqual(self.client.put(f"/api/rooms/{self.room.id}/", {**body, "room_number": "101"}, format="json").status_code, 200)
        self.assertEqual(self.client.delete(f"/api/rooms/{self.room.id}/").status_code, 200)
        self.assertEqual(self.client.get(f"/api/rooms/{self.room.id}/").status_code, 404)

    def test_bad_id_is_404_not_500(self):
        self.assertEqual(self.client.get("/api/rooms/not-an-id/").status_code, 404)


class BookingTests(BaseCase):
    def test_requires_login(self):
        self.assertEqual(self.client.get("/api/bookings/").status_code, 401)
        self.assertEqual(self.book(1, 3).status_code, 401)

    def test_user_saved_from_token(self):
        self.login("alice")
        r = self.book(1, 3)
        self.assertEqual(r.status_code, 201, r.data)
        self.assertEqual(Booking.objects.get().user, self.alice)
        self.assertEqual(r.data["status"], "Booked")

    def test_client_cannot_set_user_or_status(self):
        self.login("alice")
        r = self.client.post("/api/bookings/", {
            "guest_name": "A", "guest_email": "a@x.com", "room": str(self.room.id),
            "check_in": str(day(1)), "check_out": str(day(2)), "guests": 1,
            "user": self.bob.id, "status": "Cancelled"}, format="json")
        self.assertEqual(r.status_code, 201)
        b = Booking.objects.get()
        self.assertEqual(b.user, self.alice)
        self.assertEqual(b.status, "Booked")

    def test_double_booking_combinations(self):
        self.login("alice")
        self.assertEqual(self.book(10, 15).status_code, 201)
        # overlapping -> blocked
        for a, b in [(10, 15), (12, 14), (8, 11), (14, 18), (8, 20), (10, 12)]:
            r = self.book(a, b)
            self.assertEqual(r.status_code, 400, (a, b))
            self.assertEqual(r.data["message"], "This room is already booked.")
        # touching dates -> allowed (check-out day == next check-in day)
        self.assertEqual(self.book(15, 17).status_code, 201)
        self.assertEqual(self.book(7, 10).status_code, 201)

    def test_cancelled_booking_frees_room(self):
        self.login("alice")
        first = self.book(10, 15)
        self.assertEqual(self.book(11, 12).status_code, 400)
        self.assertEqual(self.client.put(f"/api/bookings/{first.data['id']}/cancel/").status_code, 200)
        self.assertEqual(self.client.put(f"/api/bookings/{first.data['id']}/cancel/").status_code, 400)
        self.assertEqual(self.book(11, 12).status_code, 201)

    def test_bad_dates_and_room(self):
        self.login("alice")
        self.assertEqual(self.book(5, 5).status_code, 400)
        self.assertEqual(self.book(5, 3).status_code, 400)
        self.assertEqual(self.book(-3, 2).status_code, 400)
        r = self.client.post("/api/bookings/", {"guest_name": "A", "guest_email": "a@x.com", "room": "nope",
                                                "check_in": str(day(1)), "check_out": str(day(2)), "guests": 1}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_users_are_isolated(self):
        self.login("alice")
        bid = self.book(1, 3).data["id"]
        self.login("bob")
        self.assertEqual(self.client.get("/api/bookings/").data, [])
        for call in (self.client.get, self.client.put, self.client.delete):
            self.assertEqual(call(f"/api/bookings/{bid}/").status_code, 404)
        self.assertEqual(self.client.put(f"/api/bookings/{bid}/cancel/").status_code, 404)
        self.login("alice")
        self.assertEqual(len(self.client.get("/api/bookings/").data), 1)
        self.assertEqual(self.client.get(f"/api/bookings/{bid}/").status_code, 200)

    def test_update_own_booking(self):
        self.login("alice")
        bid = self.book(1, 3).data["id"]
        r = self.client.put(f"/api/bookings/{bid}/", {
            "guest_name": "Alice B", "guest_email": "a@x.com", "room": str(self.room.id),
            "check_in": str(day(1)), "check_out": str(day(4)), "guests": 3}, format="json")
        self.assertEqual(r.status_code, 200, r.data)
        self.assertEqual(self.client.delete(f"/api/bookings/{bid}/").status_code, 200)

    def test_admin_sees_all(self):
        self.login("alice"); self.book(1, 3)
        self.login("boss")
        self.assertEqual(len(self.client.get("/api/bookings/").data), 1)


class OrderTests(BaseCase):
    def make_booking(self, who="alice"):
        self.login(who)
        return self.book(1, 3).data["id"]

    def order(self, bid, items, **extra):
        return self.client.post("/api/orders/", {"booking_id": bid, "items": items, **extra}, format="json")

    def test_requires_login(self):
        self.assertEqual(self.client.post("/api/orders/", {}, format="json").status_code, 401)
        self.assertEqual(self.client.get("/api/orders/").status_code, 401)

    def test_price_is_calculated_by_server(self):
        bid = self.make_booking()
        r = self.order(bid, [{"id": str(self.pizza.id), "quantity": 3, "price": 0.01}],
                       total=0.01, payment_status="Failed", order_status="Cancelled",
                       customer_name="Alice", customer_email="a@x.com")
        self.assertEqual(r.status_code, 201, r.data)
        self.assertEqual(Decimal(r.data["total"]), Decimal("31.50"))
        self.assertEqual(Decimal(r.data["items"][0]["price"]), Decimal("10.50"))
        self.assertEqual(r.data["payment_status"], "Paid")
        self.assertEqual(r.data["order_status"], "Confirmed")
        self.assertEqual(r.data["payment_method"], "Dummy Payment")
        self.assertEqual(r.data["room_number"], "101")
        self.assertEqual(r.data["items"][0]["food"], "Pizza")
        self.assertEqual(Order.objects.get().user, self.alice)

    def test_phone_is_optional(self):
        bid = self.make_booking()
        r = self.order(bid, [{"id": str(self.pizza.id), "quantity": 1}], customer_phone="")
        self.assertEqual(r.status_code, 201, r.data)

    def test_validation(self):
        bid = self.make_booking()
        pid = str(self.pizza.id)
        self.assertEqual(self.order(bid, []).status_code, 400)
        self.assertEqual(self.order(bid, [{"id": pid, "quantity": 0}]).status_code, 400)
        self.assertEqual(self.order(bid, [{"id": pid, "quantity": -2}]).status_code, 400)
        self.assertEqual(self.order(bid, [{"id": pid, "quantity": "abc"}]).status_code, 400)
        self.assertEqual(self.order(bid, [{"id": "missing", "quantity": 1}]).status_code, 400)
        r = self.order(bid, [{"id": str(self.soup.id), "quantity": 1}])
        self.assertEqual(r.status_code, 400)
        self.assertIn("not available", r.data["message"])
        self.assertEqual(self.order("", [{"id": pid, "quantity": 1}]).status_code, 400)
        self.assertEqual(Order.objects.count(), 0)   # nothing half-saved

    def test_booking_ownership_and_state(self):
        bid = self.make_booking("alice")
        self.login("bob")
        r = self.order(bid, [{"id": str(self.pizza.id), "quantity": 1}])
        self.assertEqual(r.status_code, 404)
        self.assertEqual(r.data["message"], "Your booking was not found.")
        self.login("alice")
        self.client.put(f"/api/bookings/{bid}/cancel/")
        self.assertEqual(self.order(bid, [{"id": str(self.pizza.id), "quantity": 1}]).status_code, 400)

    def test_orders_are_isolated(self):
        bid = self.make_booking("alice")
        oid = self.order(bid, [{"id": str(self.pizza.id), "quantity": 1}]).data["id"]
        self.login("bob")
        self.assertEqual(self.client.get("/api/orders/").data, [])
        self.assertEqual(self.client.get(f"/api/orders/{oid}/").status_code, 404)
        self.assertEqual(self.client.delete(f"/api/orders/{oid}/").status_code, 403)
        self.assertEqual(self.client.put(f"/api/orders/{oid}/", {"order_status": "Done"}, format="json").status_code, 403)
        self.login("alice")
        self.assertEqual(self.client.get(f"/api/orders/{oid}/").status_code, 200)
        self.assertEqual(len(self.client.get("/api/orders/").data), 1)
        self.login("boss")
        self.assertEqual(len(self.client.get("/api/orders/").data), 1)
        r = self.client.put(f"/api/orders/{oid}/", {"order_status": "Delivered"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["order_status"], "Delivered")
