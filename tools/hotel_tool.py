import json

def search_hotels(city):
    with open("data/hotels.json", "r") as f:
        hotels = json.load(f)

    results = []

    for hotel in hotels:
        if hotel["city"].lower() == city.lower():
            results.append(hotel)

    if not results:
        return "No hotels found"

    # Grabs the hotel with the highest score out of 5 stars
    best_hotel = max(results, key=lambda x: x["stars"])

    return best_hotel