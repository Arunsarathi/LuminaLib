# LuminaLib — Full Codebase Tutorial

This tutorial provides a deep dive into every file of the LuminaLib project. It is organized by the layers of **Clean Architecture**, explaining the flow from business logic to infrastructure and presentation.

---

## 🏗️ Root Configuration

- **[.env.example](file:///c:/Users/HP/Desktop/task/LuminaLib_old/.env.example)**: A template for environment variables. It defines credentials for the DB, LLM providers (`ollama` or `mock`), and storage types.
- **[Dockerfile](file:///c:/Users/HP/Desktop/task/LuminaLib_old/Dockerfile)**: Instructions for building the application container. Uses Python 3.11-slim for a small, efficient image.
- **[docker-compose.yml](file:///c:/Users/HP/Desktop/task/LuminaLib_old/docker-compose.yml)**: Orchestrates the multi-container setup (FastAPI App, PostgreSQL, and Ollama for local AI).
- **[requirements.txt](file:///c:/Users/HP/Desktop/task/LuminaLib_old/requirements.txt)**: Lists all Python dependencies, including FastAPI, SQLAlchemy, and testing libraries like `pytest`.
- **[ARCHITECTURE.md](file:///c:/Users/HP/Desktop/task/LuminaLib_old/ARCHITECTURE.md)**: High-level architectural overview and design decisions.

---

## 🌍 Domain Layer (`app/domain`)
*The stable core of the application. Contains business entities and contracts.*

### Models (`app/domain/models/`)
These are Pydantic models used for data validation and passing objects between layers.
- **[user.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/models/user.py)**: Handles User signup and login schemas.
- **[book.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/models/book.py)**: Defines the internal representation of a book (Title, Author, Tags).
- **[borrow.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/models/borrow.py)**: Logic-free schema for tracking who borrowed what.
- **[review.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/models/review.py)**: Schema for ratings and comments.
- **[analysis.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/models/analysis.py)**: Structure for AI-generated summaries and sentiment data.

### Interfaces (`app/domain/interfaces/`)
Abstract Base Classes (ABCs) that define *what* a component should do, not *how*.
- **[storage.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/interfaces/storage.py)**: Defines `save_file` and `delete_file` methods.
- **[llm.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/interfaces/llm.py)**: Contract for the `complete` method used to call AI models.
- **[recommendation.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/domain/interfaces/recommendation.py)**: Internal contract for generating book suggestions.

---

## 🛠️ Infrastructure Layer (`app/infrastructure`)
*Concrete implementations of external systems like Databases and APIs.*

### Database (`app/infrastructure/db/`)
- **[session.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/infrastructure/db/session.py)**: Sets up the Async SQLAlchemy engine and session factory.
- **[base.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/infrastructure/db/base.py)**: The `DeclarativeBase` that all SQLAlchemy models inherit from.
- **Models (`models/`)**: SQLAlchemy classes that map Domain entities to actual PostgreSQL tables.

### AI & Prompts (`app/infrastructure/llm/`)
- **[prompts.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/infrastructure/llm/prompts.py)**: The "brain" of the AI integration. Contains the `SUMMARIZATION_SYSTEM_PROMPT` and other templates used to guide the LLM's output.
- **[ollama_provider.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/infrastructure/llm/ollama_provider.py)**: Implementation of `ILLMProvider` that calls a local Llama 3 instance via HTTP.
- **[groq_provider.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/infrastructure/llm/groq_provider.py)**: Cloud-based implementation of `ILLMProvider` that uses the Groq API for high-speed inference.

### External Providers
- **[local_storage.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/infrastructure/storage/local_storage.py)**: Saves uploaded PDFs to a local directory on the server.

---

## 🏎️ Application Layer (`app/application`)
*The "Engine Room" where business rules are enforced.*

- **[book_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/application/book_service.py)**: Orchestrates the complex "Upload Book" process (File Save -> DB Create -> Trigger AI).
- **[intelligence_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/application/intelligence_service.py)**: Contains the logic for building AI prompts and updating the `BookAnalysis` records with summaries.

---

## 🔌 Presentation Layer (`app/presentation`)
*The entry points. FastAPI Routers and Wiring.*

- **[main.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/main.py)**: The app's entry point. Initializes FastAPI, attaches CORS middleware, and includes all routers.
- **[dependencies.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/presentation/dependencies.py)**: The most important file for "wiring". It handles **Dependency Injection**, deciding whether to use the `Ollama` provider or a `Mock` provider based on your `.env` settings.
- **API Routers (`api/`)**: Handle HTTP requests, call Services, and return JSON responses.

---

## 🛡️ Core Utils (`app/core`)

- **[config.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/core/config.py)**: Uses Pydantic-Settings to load and validate variables from `.env`.
- **[security.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/app/core/security.py)**: Contains the cryptography logic for password hashing (Bcrypt) and JWT token generation/validation.

---

## 🧪 Testing (`tests/`)

- **[conftest.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/tests/conftest.py)**: Shared Pytest fixtures that mock the database and AI, allowing you to test code without a running server.
- **[test_book_service.py](file:///c:/Users/HP/Desktop/task/LuminaLib_old/tests/test_book_service.py)**: Verifies that books are correctly uploaded and stored.
