from langchain_ollama import ChatOllama
from langchain_core.tools import Tool
from dotenv import load_dotenv

from tools.flight_tool import search_flights
from tools.hotel_tool import search_hotels
from tools.places_tool import search_places
from tools.weather_tool import get_weather

load_dotenv()

# Using the fast model configuration
llm = ChatOllama(model="llama3.2", temperature=0)

def run_agent(user_query):
    try:
        # Step 1: Safely pull data from your local JSON files first
        flight_data = str(search_flights("Delhi", "Goa"))
        hotel_data = str(search_hotels("Goa"))
        places_data = str(search_places("Goa"))
        weather_data = str(get_weather())
        
        # Step 2: Feed the raw data directly into a clean prompt string
        prompt = f"""
        You are an AI travel planning assistant. 
        The user wants to plan a trip: "{user_query}"
        
        Here is the relevant data retrieved from the system databases:
        - Flights Data: {flight_data}
        - Best Hotel Data: {hotel_data}
        - Top Tourist Places: {places_data}
        - Destination Weather Forecast: {weather_data}
        
        Combine this data to build a beautifully formatted response matching the user's plan.
        """
        
        # Step 3: Let the local model process it cleanly
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error executing agent: {str(e)}"