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
```
---

## 📁 Project Structure
```text
Weather-assistant/
├── templates/
│   └── chat.html           # Web UI layout and geolocation script
├── .env.example            # Environment variable template
├── .gitignore              # Ignored files (secrets, database, cache)
├── agent.py                # AI agent definition, tools, and checkpointer
├── app.py                  # Flask web server and session management
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies
```

