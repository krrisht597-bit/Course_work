from django.http import JsonResponse


# Task 3: Function-based API endpoint
# Access at /api/hello_spotify/
def hello_spotify(request):
    return JsonResponse({"message": "Hello, Spotify Fans!"})


# ---------------------------------------------------------------------------
# Task 4: JSON vs XML comparison
#
# JSON and XML are both formats used to exchange data between a client and a
# server. JSON is lightweight, uses key-value pairs, and is the default
# format used by Django REST Framework. XML is more verbose, uses opening
# and closing tags for every element, and is mostly seen in older/enterprise
# systems (e.g. SOAP APIs). Below is a sample response for a Flipkart
# product ("name" and "price") shown in both formats.
#
# JSON representation:
# {
#   "name": "Samsung Galaxy M14 5G",
#   "price": 13999
# }
#
# XML representation:
# <product>
#     <name>Samsung Galaxy M14 5G</name>
#     <price>13999</price>
# </product>
#
# JSON is shorter and easier to parse in JavaScript/Python, which is why
# most modern REST APIs (including DRF) use JSON as the default response
# format, while XML is heavier due to the repeated tags but is still used
# where strict document validation (XSD schemas) is required.
# ---------------------------------------------------------------------------
