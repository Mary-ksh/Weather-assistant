# 🌤️ AI Weather Assistant

An interactive AI-powered weather chatbot built with Flask, LangChain, Google Gemini, and OpenWeatherMap API.

## Features
- **Browser Geolocation:** Automatically detects user coordinates via browser GPS when permitted.
- **Smart Tool Routing:** Uses Gemini to dynamically invoke reverse-geocoding and live weather endpoints.
- **Stateful Memory:** Persists chat conversations per session with SQLite checkpoints.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<repo-name>.git
   cd <repo-name>