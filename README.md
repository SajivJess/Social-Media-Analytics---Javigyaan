# Jalvigyaan - NLP News & Social Media Aggregator

This project aggregates news and social media posts (Twitter, Facebook, Instagram) for a given city and keywords, using Flask as the backend and React as the frontend.

## Features

- Search Google News, Twitter, Facebook, and Instagram for posts related to a city and keywords.
- Simple web UI (React) and REST API (Flask).
- Uses Apify actors for Facebook and Instagram scraping.

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd Jalvigyaan - NLP
```

### 2. Python backend setup

- **Python 3.8+ required**
- (Recommended) Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

- Install backend dependencies:

```bash
pip install -r requirements.txt
```

- To run the Flask server (for development):

```bash
python app.py
```

Or with Gunicorn (for production):

```bash
gunicorn app:app
```

### 3. Frontend setup

```bash
cd frontend
npm install
npm start
```

The frontend will run on [http://localhost:3000](http://localhost:3000) and proxy API requests to the backend.

## Configuration

- API keys for Twitter, Apify, etc. are currently hardcoded for development. Replace them with your own in the respective service files for production use.

## Directory Structure

```
Jalvigyaan - NLP/
├── app.py
├── requirements.txt
├── services/
│   ├── news_service.py
│   ├── twitter_service.py
│   ├── facebook_service.py
│   └── instagram_service.py
├── frontend/
│   ├── src/
│   └── public/
└── ...
```

## .gitignore

A `.gitignore` is included to avoid committing virtual environments, cache, and other unnecessary files.

## Notes

- For Facebook/Instagram scraping, Apify actors are used and may require valid Apify API tokens.
- For Twitter, a third-party API is used; ensure you have access or replace with your own integration.
- For deployment, use Docker or Apify actor as per your needs.

## Pushing to GitHub

This project is tracked at:  
https://github.com/SajivJess/Social-Media-Analytics---Javigyaan.git

To push your local changes:

```bash
git remote add origin https://github.com/SajivJess/Social-Media-Analytics---Javigyaan.git
git add .
git commit -m "Initial commit"
git push -u origin main
```

If the branch is not `main`, replace `main` with your branch name.

