# LuminaLib — Intelligent Digital Library System

LuminaLib is a production-ready backend system for managing a digital library with built-in AI intelligence for summarization and sentiment analysis.

## Features
- **JWT Auth**: Stateless authentication and protected routes.
- **Book Ingestion**: Real file handling (PDF/Text) with abstracted storage.
- **AI Layers**:
  - Auto-summarization of books upon upload.
  - Rolling sentiment analysis of user reviews.
- **Recommendations**: Content-based filtering based on user borrow history.
- **Clean Architecture**: Decoupled layers for maintainability and swappability.

## Tech Stack
- Python 3.11+
- FastAPI (Async)
- PostgreSQL
- SQLAlchemy (Async)
- Docker & Docker Compose
- Ollama (Local LLM) / Mock LLM

## Quick Start (One Command)

1. Create a `.env` file from the example:
```bash
cp .env.example .env
```
(Adjust `LLM_PROVIDER=mock` if you don't want to run a local LLM container).

2. Start the system:
```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.
Swagger UI documentation: `http://localhost:8000/docs`.

## API Endpoints Overview

### Auth
- `POST /auth/signup`: Create account.
- `POST /auth/login`: Get JWT token.

### Books
- `POST /books`: Upload book (Multi-part form).
- `GET /books`: List books (Paginated).
- `POST /books/{id}/borrow`: Borrow a book.
- `POST /books/{id}/return`: Return a book.

### Reviews
- `POST /books/{id}/reviews`: Submit rating and comment (Requires borrow history).

### Intelligence
- `GET /books/{id}/analysis`: Get LLM-generated summary and sentiment analysis.
- `GET /recommendations`: Get personalized book suggestions.

## Configuration
All settings are in `.env`. Key toggles:
- `LLM_PROVIDER`: `ollama` or `mock`.
- `STORAGE_PROVIDER`: `local` (S3 implementation stub available).
- `RECOMMENDATION_ENGINE`: `content_based`.
