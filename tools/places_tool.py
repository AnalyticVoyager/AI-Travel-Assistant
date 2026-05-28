import json

def search_places(city):
    with open("data/places.json", "r") as f:
        places = json.load(f)

    results = []

    for place in places:
        if place["city"].lower() == city.lower():
            results.append(place)

    return results[:5]