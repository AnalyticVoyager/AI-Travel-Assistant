import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=15.2993&longitude=74.1240&daily=temperature_2m_max&timezone=auto"

    response = requests.get(url)
    data = response.json()

    return data["daily"]