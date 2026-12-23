import requests
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


# ---------------------------------------------------------------------------
# Task 1: /api/music-weather/<city>/
# Fetches the current weather for a given city using the OpenWeatherMap API
# and returns temperature + description, framed as "weather for a festival".
# ---------------------------------------------------------------------------
@api_view(['GET'])
def music_weather(request, city):
    api_key = settings.OPENWEATHER_API_KEY
    if not api_key:
        return Response(
            {'error': 'Server is missing OPENWEATHER_API_KEY. Set it in your .env file.'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': api_key, 'units': 'metric'}

    try:
        response = requests.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException as exc:
        return Response(
            {'error': f'Could not reach OpenWeatherMap: {exc}'},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    if response.status_code == 404:
        return Response(
            {'error': f'City "{city}" not found.'},
            status=status.HTTP_404_NOT_FOUND,
        )

    if response.status_code != 200:
        return Response(
            {'error': 'Failed to fetch weather data.', 'details': response.text},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    data = response.json()

    result = {
        'city': data.get('name', city),
        'temperature_celsius': data['main']['temp'],
        'feels_like_celsius': data['main']['feels_like'],
        'description': data['weather'][0]['description'],
        'festival_ready': data['weather'][0]['main'].lower() not in ('rain', 'thunderstorm', 'snow'),
    }
    return Response(result, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# Task 2: /api/food-location/?restaurant=<name>
# Uses the Google Maps Geocoding API to find a restaurant's lat/lng.
# ---------------------------------------------------------------------------
@api_view(['GET'])
def food_location(request):
    restaurant = request.query_params.get('restaurant')
    if not restaurant:
        return Response(
            {'error': 'Query parameter "restaurant" is required, e.g. ?restaurant=Dominos'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    api_key = settings.GOOGLE_MAPS_API_KEY
    if not api_key:
        return Response(
            {'error': 'Server is missing GOOGLE_MAPS_API_KEY. Set it in your .env file.'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    url = 'https://maps.googleapis.com/maps/api/geocode/json'
    params = {'address': restaurant, 'key': api_key}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        return Response(
            {'error': f'Could not reach Google Maps API: {exc}'},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    data = response.json()
    api_status = data.get('status')

    if api_status == 'ZERO_RESULTS':
        return Response(
            {'error': f'No location found for "{restaurant}".'},
            status=status.HTTP_404_NOT_FOUND,
        )

    if api_status != 'OK':
        return Response(
            {'error': f'Google Maps API returned status "{api_status}".',
             'details': data.get('error_message', '')},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    top_result = data['results'][0]
    location = top_result['geometry']['location']

    result = {
        'query': restaurant,
        'formatted_address': top_result.get('formatted_address'),
        'latitude': location['lat'],
        'longitude': location['lng'],
    }
    return Response(result, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# Task 3: /api/country-info/<country_name>/
# Uses the REST Countries API to fetch population and capital.
# ---------------------------------------------------------------------------
@api_view(['GET'])
def country_info(request, country_name):
    # Note: restcountries.com v3.1 (the original free API) was deprecated.
    # apicountries.com is a free, keyless mirror that serves the same kind
    # of country data, so we use that instead.
    url = f'https://www.apicountries.com/name/{country_name}'

    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException as exc:
        return Response(
            {'error': f'Could not reach country API: {exc}'},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    if response.status_code == 404:
        return Response(
            {'error': f'Country "{country_name}" not found.'},
            status=status.HTTP_404_NOT_FOUND,
        )

    if response.status_code != 200:
        return Response(
            {'error': 'Failed to fetch country data.', 'details': response.text},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    data = response.json()

    # The API is expected to return a list of matching countries.
    # If it returns something else (e.g. an error object), handle it
    # gracefully instead of crashing with a KeyError/IndexError.
    if not isinstance(data, list) or len(data) == 0:
        return Response(
            {'error': f'Country "{country_name}" not found or API returned an unexpected format.',
             'details': data},
            status=status.HTTP_404_NOT_FOUND,
        )

    # The API does a partial/fuzzy match, so searching "india" can also
    # match "British Indian Ocean Territory". Prefer an exact (case-
    # insensitive) name match if one exists; otherwise fall back to the
    # first result.
    exact_match = next(
        (c for c in data if c.get('name', '').lower() == country_name.lower()),
        None,
    )
    data = exact_match or data[0]

    result = {
        'name': data.get('name'),
        'capital': data.get('capital'),
        'population': data.get('population'),
        'region': data.get('region'),
        'subregion': data.get('subregion'),
        'flag': data.get('flags', {}).get('png'),
    }
    return Response(result, status=status.HTTP_200_OK)

# ---------------------------------------------------------------------------
# Task 4: /api/github-repos/<username>/
# Fetches public repositories for a given GitHub username and returns
# just the repo names as JSON.
# ---------------------------------------------------------------------------
@api_view(['GET'])
def github_repos(request, username):
    url = f'https://api.github.com/users/{username}/repos'
    headers = {'Accept': 'application/vnd.github+json'}

    try:
        response = requests.get(url, headers=headers, timeout=10)
    except requests.exceptions.RequestException as exc:
        return Response(
            {'error': f'Could not reach GitHub API: {exc}'},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    if response.status_code == 404:
        return Response(
            {'error': f'GitHub user "{username}" not found.'},
            status=status.HTTP_404_NOT_FOUND,
        )

    if response.status_code != 200:
        return Response(
            {'error': 'Failed to fetch repositories.', 'details': response.text},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    repos = response.json()
    repo_names = [repo['name'] for repo in repos]

    result = {
        'username': username,
        'repo_count': len(repo_names),
        'repositories': repo_names,
    }
    return Response(result, status=status.HTTP_200_OK)