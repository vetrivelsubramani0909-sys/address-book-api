# Address Book API (FastAPI)

## Features
- Create, Update, Delete addresses
- Store latitude & longitude
- SQLite database
- Distance-based search (Haversine formula)

## Setup Instructions

1. Create virtual environment
python -m venv venv

2. Activate
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run application
uvicorn app.main:app --reload

5. Open Swagger UI
http://127.0.0.1:8000/docs

## API Endpoints
- POST /addresses/
- GET /addresses/
- PUT /addresses/{id}
- DELETE /addresses/{id}
- GET /addresses/nearby/

## Tech Stack
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic