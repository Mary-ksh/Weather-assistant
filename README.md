# 🌤️ AI Weather Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0%2B-black?logo=flask)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![Gemini](https://img.shields.io/badge/Google%20Gemini-Flash-orange?logo=google)
![License](https://img.shields.io/badge/License-MIT-purple)

An intelligent, location-aware weather assistant powered by **Flask**, **LangChain**, and **Google Gemini**. The agent automatically detects user location coordinates, dynamically routes requests via custom tool calling, and maintains conversational context across sessions.

---

## 🚀 Key Features

* **📍 Automatic Geolocation:** Detects GPS coordinates directly via the browser's Geolocation API.
* **🧠 Dynamic Tool Calling:** Employs Gemini to decide when to call reverse-geocoding (OpenStreetMap Nominatim) and live weather data endpoints (OpenWeatherMap).
* **💬 Stateful Conversation:** Implements persistent session checkpointing with SQLite via LangGraph.
* **🌡️ Smart Units:** Automatically formats temperature output (Celsius vs. Fahrenheit) based on country-specific conventions.

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **AI & LLM Orchestration:** Google Gemini (`gemini-2.5-flash`), LangChain, LangGraph
* **Data Sources & APIs:** OpenWeatherMap API, OpenStreetMap Nominatim
* **Persistence:** SQLite Checkpointer (`SqliteSaver`)
* **Frontend:** HTML5, CSS3, JavaScript (Geolocation API)

---

## 🏗️ Architecture & Agent Flow

```text
User Message / GPS
       │
       ▼
┌──────────────┐      Invoke       ┌────────────────────────┐
│ Flask Server │ ────────────────► │ LangChain Agent        │
│  (app.py)    │                   │ (Google Gemini Flash)  │
└──────────────┘                   └───────────┬────────────┘
       ▲                                       │
       │                                       │ Tool Calls
       │ Output                                ▼
┌──────────────┐                   ┌────────────────────────┐
│  Web UI Chat │                   │ 1. get_location()      │
│ (chat.html)  │                   │ 2. get_weather()       │
└──────────────┘                   └────────────────────────┘
# 🌤️ AI Weather Assistant

An interactive AI-powered weather chatbot built with Flask, LangChain, Google Gemini, and OpenWeatherMap API.

## Features
- **Browser Geolocation:** Automatically detects user coordinates via browser GPS when permitted.
- **Smart Tool Routing:** Uses Gemini to dynamically invoke reverse-geocoding and live weather endpoints.
- **Stateful Memory:** Persists chat conversations per session with SQLite checkpoints.

## Project Structure
```text
weather-assistant/
├── templates/
│   └── chat.html
├── .env.example
├── .gitignore
├── agent.py
├── app.py
├── README.md
└── requirements.txt