import json

def search_flights(source, destination):
    with open("data/flights.json", "r") as f:
        flights = json.load(f)

    results = []

    for flight in flights:
        if (
            flight["from"].lower() == source.lower()
            and flight["to"].lower() == destination.lower()
        ):
            results.append(flight)

    if not results:
        return "No flights found"

    # Finds the absolute cheapest flight option from your data array
    cheapest = min(results, key=lambda x: x["price"])

    return cheapest