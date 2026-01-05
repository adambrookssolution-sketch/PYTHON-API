# Python API

A REST API built with FastAPI and Python.

## Tech Stack

- **Framework**: FastAPI
- **Language**: Python 3.11+
- **ORM**: SQLAlchemy
- **Database**: PostgreSQL
- **Testing**: pytest

## Project Structure

```
python-api/
├── app/
│   ├── api/           # API endpoints
│   ├── models/        # Database models
│   └── services/      # Business logic
├── tests/             # Test files
├── requirements.txt   # Dependencies
└── main.py           # Application entry
```

## Installation

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Application

```bash
uvicorn main:app --reload
```

Open [http://localhost:8000/docs](http://localhost:8000/docs) for API documentation.

## Testing

```bash
pytest
```

## License

MIT License
