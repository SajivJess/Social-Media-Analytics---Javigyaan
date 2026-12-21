# Jalvigyaan — Disaster & Social Media Analytics Aggregator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-000000?style=for-the-badge&logo=flask&logoColor=white)
![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Apify](https://img.shields.io/badge/Apify-SDK%20%26%20Selenium-97D700?style=for-the-badge&logo=apify&logoColor=black)

**Multi-source news and social media monitoring platform aggregating Google News, Twitter/X, Facebook, and Instagram updates by city and keywords.**

</div>

---

## Table of Contents

- [Project Description](#-project-description)
- [Innovation & Key Highlights](#-innovation--key-highlights)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)

---

## Project Description

**Jalvigyaan** (built for water-related hazard and regional incident monitoring such as floods or tsunamis) is a full-stack aggregation system consisting of:

1. **Flask REST API (`app.py` + `services/`)** — Exposes `POST /api/search` to query city- and keyword-filtered situational updates across **Google News**, **Twitter/X**, **Facebook**, and **Instagram**.
2. **Custom Apify Selenium Actor (`services/JALVIGYAAN/`)** — Containerized Python + Selenium Chrome Actor built on `apify/actor-python-selenium:3.13` that crawls city municipal Facebook pages (`chennai`, `mumbai`, `delhi`) and Instagram hashtag feeds, filtering posts by target keywords.
3. **React Search Dashboard (`frontend/`)** — Clean web UI allowing responders or analysts to input a city, search radius, and comma-separated keywords and view categorized cards with inline external link detection (`linkify`), media thumbnails, profile avatars, and engagement counts.

---

## Innovation & Key Highlights

- **Unified Multi-Channel Incident Feed**: Consolidates official Google News feeds (`gnews`), Twitter/X results when available, and Apify-powered Facebook (`ApifyClient`) and Instagram scrapers behind a single normalized JSON response (`POST /api/search`).
- **Progressive Time-Window News Fallback (`services/news_service.py`)**: Automatically widens Google News lookback windows (`2h` → `1d` → `3d`) when recent articles are sparse, ensuring rapid breaking updates without empty responses.
- **Official Disaster Agency & City Feed Routing**: Targets authoritative Facebook feeds (`HQNDRF`, `NDMA.in`) via `services/facebook_service.py` and curated city Instagram accounts (`chennai`, `mumbai`, `delhi`, `kolkata`, `bangalore`, `hyderabad`) via `services/instagram_service.py`.
- **Custom Dual-Platform Apify Actor (`services/JALVIGYAAN/src/main.py`)**: Pairs Apify's async `Actor` runtime and `RequestQueue` with headless Chrome/Selenium to extract both Facebook municipal posts and Instagram hashtag posts filtered by incident keywords.
- **Environment-Driven Credential Loading**: Externalizes `APIFY_TOKEN`, `APIFY_ACTOR_ID`, and `TWITTER_API_KEY` via environment variables with safe fallbacks when tokens are unconfigured.

---

## Features

- **Cross-Platform Search (`POST /api/search`)**: Accepts `{ location: { city }, radius, keywords }` and returns counts plus structured post lists for Google News, Twitter, Facebook, and Instagram.
- **Google News Aggregation (`services/news_service.py`)**: Fetches Indian English news results with titles, summaries, publication timestamps, publisher names, and article URLs.
- **Twitter/X Advanced Search (`services/twitter_service.py`)**: [TwitterAPI.io](https://twitterapi.io/) shut down on 2026-12-19. On HTTP 410 with `service_discontinued`, the API stops searching further keywords, sets `twitter.error` to `service_discontinued`, and keeps any earlier posts and the other feeds.
- **Facebook & Instagram Services (`services/facebook_service.py`, `services/instagram_service.py`)**: Integrates `apify_client` actors (`KoJrdxJCTtpon81KY` for Facebook posts and `shu8hvrXbJbY3Eb9W` for Instagram posts) with normalized metadata (likes, comments, shares, media thumbnails, timestamps).
- **React UI (`frontend/src/App.js`)**: Proxies requests to `http://localhost:5000`, displays loading/error states, linkifies URLs in tweets/posts, and renders Facebook media/reactions and Instagram post images.
- **API Verification Scripts (`test_api.py`, `test_full_api.py`)**: Local CLI test scripts for verifying `POST /api/search` responses.

---

## Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend API** | Python 3.8+, Flask, `flask-cors`, Gunicorn, `requests` | REST endpoint (`POST /api/search`), service orchestration, CORS support |
| **News Retrieval** | `gnews` | Google News article retrieval with dynamic lookback windows |
| **Social Scraping** | `apify-client`, Apify SDK (`apify < 3.0`), Selenium (`apify/actor-python-selenium:3.13`) | Apify actor execution (`services/facebook_service.py`, `services/instagram_service.py`, `services/JALVIGYAAN/`) |
| **Frontend UI** | React 18 (`react-scripts` 5.0.1) | Interactive city/radius/keyword search interface with dev proxy to Flask |

---

## Project Structure

```text
Jalvigyaan - NLP/
├── .gitignore                          # Ignores .env*, venvs, node_modules/, Apify storage/
├── app.py                              # Flask API server & multi-service search endpoint
├── requirements.txt                    # Flask, gnews, requests, gunicorn, flask-cors
├── test_api.py                         # Quick POST /api/search smoke test
├── test_full_api.py                    # End-to-end API response validation script
├── README.md                           # Project documentation
├── services/
│   ├── news_service.py                 # Google News search (2h -> 1d -> 3d fallback)
│   ├── twitter_service.py              # Twitter/X search via twitterapi.io
│   ├── facebook_service.py             # ApifyClient Facebook post scraper (NDRF / NDMA)
│   ├── instagram_service.py            # ApifyClient city Instagram post scraper
│   └── JALVIGYAAN/                      # Custom Apify Python + Selenium Actor
│       ├── .actor/
│       │   ├── actor.json              # Actor metadata
│       │   └── input_schema.json       # Actor input JSON schema
│       ├── Dockerfile                  # apify/actor-python-selenium:3.13 container
│       ├── requirements.txt            # apify < 3.0, selenium
│       └── src/
│           ├── __init__.py
│           ├── __main__.py
│           └── main.py                 # Async Apify + Selenium Facebook/Instagram scraper
└── frontend/
    ├── package.json                    # React 18 app with proxy -> http://localhost:5000
    ├── public/
    │   └── index.html
    └── src/
        ├── App.js                      # Search form & multi-platform results viewer
        └── index.js
```

---

## Getting Started

### Prerequisites
- Python **3.8+**
- Node.js **16+** & npm
- Optional: Apify API token for Facebook and Instagram

### 1. Clone the repository
```bash
git clone https://github.com/SajivJess/Social-Media-Analytics---Javigyaan.git
cd "Social-Media-Analytics---Javigyaan"
```

### 2. Backend Setup (Flask)
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
pip install apify-client
python app.py
```
For production with Gunicorn:
```bash
gunicorn app:app
```
The Flask server runs on `http://localhost:5000`.

### 3. Frontend Setup (React)
```bash
cd frontend
npm install
npm start
```
The React dashboard opens at `http://localhost:3000` and proxies `/api/search` to `http://localhost:5000`.

### 4. Custom Apify Actor (`services/JALVIGYAAN/`, optional)
```bash
cd services/JALVIGYAAN
apify login
apify run    # Run locally
apify push   # Deploy to Apify Platform
```

---

## Environment Variables

Set the following environment variables in your shell or `.env` file (never commit `.env`):

| Variable | Required | Description |
| :--- | :--- | :--- |
| `APIFY_TOKEN` | For Facebook/Instagram | Your Apify personal API token |
| `APIFY_ACTOR_ID` | Optional | Custom Apify Actor ID (defaults to `VYWtT8wJIcrI5CQz1` in `app.py`) |
| `TWITTER_API_KEY` | Legacy | A new key cannot restore the discontinued Twitter search. |
