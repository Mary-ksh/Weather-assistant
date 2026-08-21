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