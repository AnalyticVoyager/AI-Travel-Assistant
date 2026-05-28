def calculate_budget(flight_price, hotel_price, days):
    food_cost = 1000 * days
    hotel_total = hotel_price * days
    total = flight_price + hotel_total + food_cost

    return {
        "flight": flight_price,
        "hotel": hotel_total,
        "food": food_cost,
        "total": total
    }