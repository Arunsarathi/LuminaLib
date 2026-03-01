# LuminaLib — Detailed System Map

This document provides a comprehensive breakdown of every file in the **LuminaLib** codebase and its specific role within the Clean Architecture.

---

## 🏗️ Core & Scaffolding

- [Dockerfile](file:///c:/Users/HP/Desktop/task/LuminaLib/Dockerfile): Defines the container image for the FastAPI application (Python 3.11-slim).
- [docker-compose.yml](file:///c:/Users/HP/Desktop/task/LuminaLib/docker-compose.yml): Orchestrates the API, PostgreSQL, and Ollama services.
- [requirements.txt](file:///c:/Users/HP/Desktop/task/LuminaLib/requirements.txt): Lists all Python dependencies (FastAPI, SQLAlchemy, asyncpg, LLM handlers, etc.).
- [.env.example](file:///c:/Users/HP/Desktop/task/LuminaLib/.env.example): Template for configuration variables.

---

## 🌍 Domain Layer (`app/domain`)
*The heart of the system. High-level business rules and interfaces.*

### Models (`app/domain/models`)
- [user.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/models/user.py): Pydantic schemas for user data validation.
- [book.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/models/book.py): Schema for books, tags, and summary.
- [borrow.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/models/borrow.py): Schema for tracking book borrowing/returning.
- [review.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/models/review.py): Schema for ratings and comments.
- [analysis.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/models/analysis.py): Schema for AI-generated intelligence (summary + sentiment).

### Interfaces (`app/domain/interfaces`)
*Abstract definitions that ensure swappability.*
- [storage.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/interfaces/storage.py): Contract for saving/retrieving files.
- [llm.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/interfaces/llm.py): Contract for calling Large Language Models.
- [recommendation.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/domain/interfaces/recommendation.py): Contract for getting book suggestions.

---

## 🛠️ Infrastructure Layer (`app/infrastructure`)
*Concrete implementations of storage, DB access, and AI providers.*

### Database (`app/infrastructure/db`)
- [base.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/base.py): The DeclarativeBase for SQLAlchemy models.
- [session.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/session.py): Async engine and session factory.
- **Models** (`app/infrastructure/db/models`):
    - [user.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/models/user.py), [book.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/models/book.py), [borrow.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/models/borrow.py), [review.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/models/review.py), [analysis.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/db/models/analysis.py): SQLAlchemy counterparts to domain models.

### Repositories (`app/infrastructure/repositories`)
*Abstraction for data persistence.*
- [base_repo.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/repositories/base_repo.py): Generic CRUD operations (Get, List, Create, Update, Delete).
- [user_repo.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/repositories/user_repo.py), [book_repo.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/repositories/book_repo.py), etc.: Specialized queries.

### Providers (`app/infrastructure/...`)
- [local_storage.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/storage/local_storage.py): Implementation for saving files to disk.
- [s3_storage.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/storage/s3_storage.py): Stub for cloud storage.
- [ollama_provider.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/llm/ollama_provider.py): Connects to local Llama 3 API.
- [mock_provider.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/llm/mock_provider.py): Fake AI for dev mode.
- [prompts.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/llm/prompts.py): Contains all instructions sent to the AI.
- [content_based.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/infrastructure/recommendation/content_based.py): Scoring logic for suggestions.

---

## 🏎️ Application Layer (`app/application`)
*Use-cases. Coordinates models and providers.*

- [auth_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/application/auth_service.py): Handles Signup, Login, and Password verification.
- [book_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/application/book_service.py): Orchestrates uploads, borrowing/returning, and file cleanup on deletion.
- [review_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/application/review_service.py): Validates borrow history before allowing a review submission.
- [intelligence_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/application/intelligence_service.py): Triggers background AI jobs for summarization and sentiment updates.
- [recommendation_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/application/recommendation_service.py): Wrapper for suggestion engines.

---

## 🔌 Presentation Layer (`app/presentation`)
*The entry points. FastAPI Routes.*

- [main.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/main.py): App initialization, middleware setting, and DB table creation on startup.
- [dependencies.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/presentation/dependencies.py): The "Wiring". Resolves all DI for services and repos. Contains JWT extraction logic.
- **API Routers** (`app/presentation/api`):
    - [auth.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/presentation/api/auth.py): Endpoint for tokens.
    - [books.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/presentation/api/books.py): CRUD + Borrow/Return + Upload logic.
    - [reviews.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/presentation/api/reviews.py): Rating submission.
    - [intel.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/presentation/api/intel.py): Analysis retrieval and customized AI suggestions.

---

## 🛡️ Core Utils (`app/core`)

- [config.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/core/config.py): Pydantic-Settings central for `.env` management.
- [security.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/core/security.py): JWT encode/decode and password hashing wrappers.
- [exceptions.py](file:///c:/Users/HP/Desktop/task/LuminaLib/app/core/exceptions.py): Custom application error types.
