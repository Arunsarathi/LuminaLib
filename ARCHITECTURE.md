# LuminaLib — Core Architecture

## 1. Clean Architecture Layers

LuminaLib follows a strict **Clean Architecture (Layered Architecture)** to ensure separation of concerns and testability.

### Domain Layer (`app/domain`)
- **Models**: Pure Pydantic models representing business entities (User, Book, Review, etc.).
- **Interfaces**: Abstract Base Classes (ABCs) that define the "contracts" for infrastructure (e.g., `IStorageProvider`, `ILLMProvider`). Business logic only depends on these interfaces, not concrete implementations.

### Infrastructure Layer (`app/infrastructure`)
- **DB (SQLAlchemy)**: Handles persistence using async SQLAlchemy ORM.
- **Repositories**: Encapsulate DB access logic, keeping the application layer clean.
- **Providers**: Concrete implementations of domain interfaces (e.g., `LocalStorageProvider`, `OllamaLLMProvider`).
- **Recommendation Engine**: Implementation of the scoring logic for book suggestions.

### Application Layer (`app/application`)
- **Services**: Orchestrate business use cases (e.g., `BookService.upload_book` saves storage, then DB metadata, then triggers background tasks).

### Presentation Layer (`app/presentation`)
- **API Routers**: FastAPI routes that handle HTTP requests/responses and validation.
- **Dependency Injection**: Tying it all together by injecting concrete implementations into services and routes.

---

## 2. DB Schema Decisions
- **PostgreSQL**: Chosen for ACID compliance and robust JSON support.
- **Async SQLAlchemy**: Used to prevent blocking the event loop during DB operations.
- **Relationships**:
  - `User` 1:N `BorrowRecord`
  - `Book` 1:N `BorrowRecord`
  - `Book` 1:1 `BookAnalysis` (Store LLM-generated intelligence)
  - `Book` 1:N `Review`

---

## 3. Async & AI Handling
- **Non-blocking API**: Summarization and sentiment analysis are triggered via FastAPI `BackgroundTasks`.
- **LLM Providers**:
  - `Ollama`: Local Llama 3 provider calling a REST API.
  - `Mock`: Deterministic provider for development without heavy hardware.
- **Intelligence Lifecycle**:
  1. Book Upload → Trigger Summarization task.
  2. Review Submission → Trigger Sentiment Analysis task.

---

## 4. Recommendation Strategy (Content-Based)
The current implementation uses a **Content-Based Filtering** approach:
1. Fetch the user's borrow history.
2. Aggregate all tags from their borrowed books.
3. Query all other books in the library.
4. Calculate a "similarity score" based on tag overlap with the user's interests.
5. Return the top N books.

---

## 5. Swappability Design
The system is built for **Interface-Driven Development**:
- Changing from Local Storage to S3 only requires creating an `S3StorageProvider` and updating the `STORAGE_PROVIDER` config.
- Business logic in `BookService` never knows *where* the file is stored, only that it *is* stored.
