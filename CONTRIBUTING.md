# Contributing to Jalvigyaan Social Media Analytics

Thank you for contributing!

## Setup & Checks

1. Install Python deps (`pip install -r requirements.txt`) and Node deps (`cd frontend && npm install`).
2. Copy `.env.example` to `.env` (Google News retrieval works out of the box with no keys; Apify and Twitter keys are optional).
3. Test backend routes before submitting changes (`python test_api.py`).
4. Never commit `.env` or Apify `services/JALVIGYAAN/storage/` run artifacts.
