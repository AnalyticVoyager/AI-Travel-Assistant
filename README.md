# 🌍 Smart AI Travel Planner Dashboard

A fully offline, localized AI Travel Assistant built using **Streamlit**, **LangChain**, and localized **Ollama (Llama 3.2)** LLM architecture. This application dynamically structures personalized travel itineraries by processing local system JSON database files.

---

## 🛠️ Project Architecture & Features
* **Interactive Frontend:** Built with a clean custom Streamlit sidebar and data visualization interface.
* **Local Processing:** Utilizes local `llama3.2` model processing to protect data privacy with zero external API fees.
* **Custom Tool Integration:** Connects seamlessly to dedicated python backend handlers parsing:
  * ✈️ Flight Records (`flights.json`)
  * 🏨 Hotel Inventories (`hotels.json`)
  * 📍 Tourist Attractions (`places.json`)
  * ☀️ Live Weather Simulators

---

## 🚀 Setup & Deployment Instructions

### 1. Install Dependencies
Ensure you have your Anaconda environment active, then run:
```bash
pip install streamlit langchain-ollama python-dotenv