# Section A — Concept Application Answers

## S1. Statelessness in REST

Statelessness means the server does not store any client session context between
requests. Every request from the mobile app or web frontend must carry **all** the
information the server needs to process it (auth token, user id, filters, etc.) —
the server never relies on memory of a previous request to understand the current one.

**Effect on the food delivery API:** instead of storing "logged-in user" or "cart
contents" in a server-side session, the API issues a token (via `TokenAuthentication`)
after login. The client sends that token in the `Authorization` header on every
request. There is no in-memory session tied to a specific server instance, so:

- Any of the app's backend servers (behind a load balancer, across multiple cities)
  can handle any request — no "sticky sessions" needed, which is essential for a
  multi-city API scaling horizontally.
- Client state (e.g. cart items) is either sent by the client each time or persisted
  in the database against the user, not held in server memory.

## S2. Serializer vs ModelSerializer

`ModelSerializer` is the better choice because it is generated directly from the
`MenuItem` model: it auto-creates fields matching the model's fields/types, auto-
generates a default `create()`/`update()` implementation, and keeps the serializer in
sync with the model when fields change — much less boilerplate and fewer chances for
the serializer and model to drift apart. A plain `Serializer` would require every
field and the full `create`/`update` logic to be hand-written and manually kept in
sync with the model.

**Two field-level validations for data integrity:**
1. `validate_price` — reject `price <= 0` (a menu item can't be free or negative).
2. `validate_name` — reject empty/whitespace-only names so every item is identifiable.

(Implemented in `api/serializers.py` → `MenuItemSerializer`.)

## S3. ModelViewSet + DefaultRouter

Five separate `APIView` classes means five sets of URL patterns to write and
maintain by hand, and any change to the URL scheme has to be repeated five times.
A `ModelViewSet` bundles all the CRUD logic for one resource into a single class,
and a `DefaultRouter` auto-generates the matching URL patterns from that one class
(`/api/orders/` and `/api/orders/<id>/`). This means:

- One class + one `router.register()` line replaces 5 view classes + 5 URL patterns.
- Adding a new resource (Menus, Restaurants) only needs one more `register()` call.

`ModelViewSet` automatically handles: **GET (list)**, **POST (create)**,
**GET (retrieve)**, **PUT/PATCH (update/partial_update)**, and **DELETE (destroy)**.

## S4. Performance & Pagination

**Likely cause:** the endpoint is returning *all* dishes across 500+ restaurants in a
single response with no `LIMIT`, no pagination — the database has to serialize a huge
result set, and the client has to download/parse all of it before rendering anything.

**Fix:** apply pagination so each response only returns a page of results.

- **PageNumberPagination** — simple `?page=2` style, returns `count`/`next`/`previous`.
  Good default choice here: it lets the UI show "Page 3 of 40", jump to a specific
  page, and the dataset (restaurant dishes) is relatively stable, so page-number
  offsets won't drift much between requests.
- **CursorPagination** — opaque cursor-based paging, no `count`, no jumping to an
  arbitrary page, but stays consistent even if rows are being inserted/deleted while
  paging (no duplicate/skipped rows) and scales better on very large tables since it
  avoids expensive `OFFSET` scans.

**Trade-off for this scenario:** since dish listings are read fairly often but not
edited every second, and users likely want page numbers / total counts, use
`PageNumberPagination` with a search filter narrowed down first (e.g. cuisine/location).

## S5. Object-Level Permission Gap

`IsAuthenticated` only checks that *some* user is logged in — it says nothing about
whether the logged-in user is allowed to see *this particular* order. That's a
**gap between authentication and authorization**: any authenticated customer can hit
`GET /api/orders/<id>/` for any id, because there's no check comparing the order's
owner to `request.user`.

**Fix:** add an object-level permission class that DRF calls automatically for
detail views (`retrieve`/`update`/`destroy`) via `check_object_permissions()`:

```python
class IsOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner_id == request.user.id
```

Attach it with `permission_classes = [IsAuthenticated, IsOwner]` on the view/viewset
(see `api/permissions.py`), and — for list views — also filter the queryset itself
by `owner=request.user` (see `MyOrdersAPIView` / `OrderViewSet` in `api/views.py`),
since object-level permission alone doesn't filter a list, only blocks direct detail
access.

## S6. Google Maps Geocoding Integration

1. **Geocode the address:** in the DRF view, take the `address` query param from the
   request and call the Google Maps Geocoding API
   (`GET https://maps.googleapis.com/maps/api/geocode/json?address=...&key=API_KEY`)
   using `requests`. Parse the JSON response's `results[0].geometry.location` to get
   `lat`/`lng`.
2. **Query nearby restaurants:** with those coordinates, compute distance to each
   restaurant's stored `latitude`/`longitude` — either with a simple Haversine
   formula in Python/SQL, or (better, at scale) using PostGIS/`django.contrib.gis`
   with a `PointField` and `.annotate(distance=Distance(...))` / `.filter(distance__lte=...)`.
3. **Return results:** serialize the restaurants within the radius, ordered by
   distance, as the API response.
4. **Practical notes:** cache repeated geocoding lookups (same address shouldn't hit
   the Google API every time), store the API key in an environment variable (never
   hard-code it), and handle Google API errors/rate limits gracefully (return a
   clear 502/503 with a message rather than crashing).
