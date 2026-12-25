# 🌊 Jalvigyaan — Disaster & Social Media Analytics Aggregator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-000000?style=for-the-badge&logo=flask&logoColor=white)
![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Apify](https://img.shields.io/badge/Apify-SDK%20%26%20Selenium-97D700?style=for-the-badge&logo=apify&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

**Multi-source disaster & civic incident monitoring platform aggregating Google News, Twitter/X, Facebook, and Instagram feeds by city and keywords.**

</div>

---

## Purpose & What Problem It Solves

During floods, cyclones, and urban disasters, situational awareness is scattered across local news bulletins and multiple social networks:

1. **Fragmented Verification:** Responders have to manually search Google News, Twitter/X, official disaster-agency Facebook pages (`HQNDRF`, `NDMA.in`), and local city Instagram feeds separately.
2. **Breaking-News Time Gap:** Static news scrapers either return stale articles or empty feeds if a strict 2-hour filter misses recent updates.
3. **Key/Token Fragility:** Simple prototypes break completely if a paid social scraping token isn't present.

**Jalvigyaan Social Media Analytics** unifies news and social streams behind a **single `POST /api/search` REST API + React Dashboard**, with progressive Google News lookbacks (`2h` → `1d` → `3d`) that work **with zero API keys**, plus optional **Twitter/X (`twitterapi.io`)** and **Apify Facebook/Instagram** scrapers when keys are provided.

---

## Key Features

- **Cross-Platform Incident Feed (`POST /api/search`):** Accepts `{ location: { city }, radius, keywords }` and returns grouped results across **Google News**, **Twitter/X**, **Facebook**, and **Instagram**.
- **Progressive Google News Retrieval (`services/news_service.py`):** Automatically expands `2h -> 1d -> 3d` windows via `gnews` until relevant city + keyword reports are found — **zero API keys required**.
- **Optional Social Scrapers (`services/`):**
  - `twitter_service.py` queries `twitterapi.io` advanced search (`TWITTER_API_KEY`) and skips cleanly when unset.
  - `facebook_service.py` & `instagram_service.py` use `apify_client` (`APIFY_TOKEN`) and skip cleanly when unset.
- **Custom Apify Selenium Actor (`services/JALVIGYAAN/`):** Deployable `apify/actor-python-selenium:3.13` actor extracting keyword-matched municipal Facebook and Instagram posts.
- **React Analytics Dashboard (`frontend/`):** Clean search UI with auto-linkified URLs (`linkify`), media previews, likes/comments/shares counts, and dev proxy to Flask `:5000`.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend API** | Python 3.8+, Flask, Flask-CORS, Gunicorn, `requests`, `python-dotenv` |
| **News Retrieval** | `gnews` (Google News RSS/search — works offline of API keys) |
| **Social Scraping (Optional)** | `apify-client`, Apify SDK (`apify < 3.0`), Selenium (`services/JALVIGYAAN/`) |
| **Frontend UI** | React 18 (`react-scripts`), native `fetch` proxy to `http://localhost:5000` |

---

## Prerequisites & Step-by-Step Installation

### Prerequisites
- **Python 3.8+** & `pip`
- **Node.js 16+** & `npm`
- **Optional:** Apify API token (`APIFY_TOKEN`) and `twitterapi.io` API key (`TWITTER_API_KEY`)

### Step 1: Clone the Repository
```bash
git clone https://github.com/SajivJess/Social-Media-Analytics---Javigyaan.git
cd Social-Media-Analytics---Javigyaan
```

### Step 2: Install & Run the Flask Backend
```bash
# Create & activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# Install backend dependencies
pip install -r requirements.txt

# Configure optional social API keys (skip or leave blank to use Google News out of the box)
cp .env.example .env

# Start the Flask API on http://localhost:5000
python app.py
```
Verify **http://localhost:5000/** returns `{"message": "Welcome to the Jalvigyaan API. Use /api/search for news search."}`.

### Step 3: Install & Run the React Dashboard (`frontend/`)
Open a second terminal:
```bash
cd frontend
npm install
npm start
```
Open **http://localhost:3000** (all `/api/search` requests proxy automatically to `http://localhost:5000`).

### Step 4: (Optional) Deploy the Custom Apify Actor (`services/JALVIGYAAN/`)
```bash
cd services/JALVIGYAAN
apify login
apify run    # Test actor locally
apify push   # Deploy to Apify Console, then set APIFY_ACTOR_ID in root .env
```

---

## Step-by-Step: How to Use Jalvigyaan NLP Analytics

### A. Using the Web Dashboard
1. Start both the Flask backend (`:5000`) and React frontend (`:3000`).
2. Enter a **City** (e.g., `Chennai`, `Mumbai`, `Delhi`), optional **Radius**, and comma-separated **Keywords** (e.g., `flood, heavy rain, rescue`).
3. Click **Search** to inspect normalized posts grouped by **Google News**, **Twitter**, **Facebook**, and **Instagram**.

### B. Calling the API Directly (`curl`)
```bash
curl -X POST http://localhost:5000/api/search \
  -H "Content-Type: application/json" \
  -d '{"location": {"city": "Chennai"}, "radius": 50, "keywords": ["flood", "rain"]}'
```

### C. Running Included Verification Scripts
With the Flask server running on port `5000`:
```bash
python test_api.py
python test_full_api.py
```

---

## Environment Variables (`.env` — see `.env.example`)

| Variable | Required | Description |
| :--- | :---: | :--- |
| `APIFY_TOKEN` | Optional | Apify API token for Facebook & Instagram scrapers |
| `APIFY_ACTOR_ID` | Optional | Custom Apify Actor ID (`VYWtT8wJIcrI5CQz1` default) |
| `TWITTER_API_KEY` | Optional | `twitterapi.io` API key for Twitter/X search |
| `PORT` | Optional | Flask HTTP port (default `5000`) |
| `FLASK_DEBUG` | Optional | Set `true` only during local debugging (`false` default) |
| `ALLOWED_ORIGINS` | Optional | Comma-separated CORS origins (default `*`) |

---

## Project Structure

```text
Social-Media-Analytics---Javigyaan/
├── .gitignore                        # Ignores .env*, venvs, node_modules/, Apify storage/
├── .env.example                      # Environment template
├── CONTRIBUTING.md
├── LICENSE                           # MIT License
├── README.md
├── app.py                            # Flask server & POST /api/search orchestrator
├── requirements.txt                  # Flask, gnews, apify-client, requests, gunicorn, dotenv
├── test_api.py & test_full_api.py    # API integration check scripts
├── services/
│   ├── news_service.py               # Google News progressive time-window fetcher
│   ├── twitter_service.py            # Twitter/X fetcher (safe skip when unconfigured)
│   ├── facebook_service.py           # Apify Facebook fetcher (safe skip when unconfigured)
│   ├── instagram_service.py          # Apify Instagram city fetcher (safe skip when unconfigured)
│   └── JALVIGYAAN/                   # Custom containerized Apify + Selenium Actor
└── frontend/                         # React 18 multi-channel search UI
```

---

## Contributing & License

See [CONTRIBUTING.md](CONTRIBUTING.md) to get started. Released under the [MIT License](LICENSE).
