# RetentionAI Backend

Production-grade FastAPI backend for SaaS churn analytics platform.

## Features

- 🔐 JWT Authentication (register/login)
- 🤖 ML-powered churn prediction
- 📊 Batch predictions (up to 1000 users)
- 🗄️ PostgreSQL database with SQLAlchemy ORM
- ✅ 85%+ test coverage
- 🐳 Docker support

## Tech Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **PostgreSQL** - Database
- **Pydantic** - Data validation
- **Scikit-learn** - ML models
- **PyJWT** - JWT tokens
- **Bcrypt** - Password hashing

## Project Structure

```
backend/
├── src/
│   ├── api/              # FastAPI routes
│   ├── services/         # Business logic
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic schemas
│   ├── ml/               # ML model management
│   ├── core/             # Config, security, logging
│   └── db/               # Database session
├── tests/                # Test suite
├── alembic/              # Database migrations
├── requirements.txt
├── Dockerfile
└── .env.example
```

## Setup

### Local Development

1. **Clone and navigate**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run database migrations**:
   ```bash
   alembic upgrade head
   ```

6. **Start development server**:
   ```bash
   uvicorn src.main:app --reload
   ```

API will be available at `http://localhost:8000`

### Docker

```bash
docker build -t retentionai-backend .
docker run -p 8000:8000 --env-file .env retentionai-backend
```

## API Endpoints

### Authentication

- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login (returns JWT)
- `GET /api/v1/auth/me` - Get current user (requires auth)

### Churn Prediction

- `POST /api/v1/predict/churn` - Predict single user churn (requires auth)
- `POST /api/v1/predict/churn/batch` - Batch prediction (requires auth)

### Health

- `GET /health` - Health check

## API Documentation

Interactive API docs available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Testing

```bash
# Run all tests with coverage
pytest

# Run specific test file
pytest tests/test_auth_service.py

# Run with coverage report
pytest --cov=src --cov-report=html
```

## Code Quality

```bash
# Format code
black src tests
isort src tests

# Check formatting
black --check src tests
isort --check-only src tests
```

## Environment Variables

Required environment variables (see `.env.example`):

- `DATABASE_URL` - PostgreSQL connection string
- `JWT_SECRET_KEY` - Secret key for JWT (min 32 chars)
- `JWT_ALGORITHM` - JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiry (default: 15)
- `CORS_ORIGINS` - Allowed CORS origins (comma-separated)

## Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Architecture

### Layered Architecture

1. **API Layer** (`/api`) - HTTP request handling
2. **Service Layer** (`/services`) - Business logic
3. **Data Layer** (`/models`, `/db`) - Database operations
4. **ML Layer** (`/ml`) - Model loading and predictions

### Key Principles

- ✅ Dependency injection for database sessions
- ✅ No business logic in route handlers
- ✅ Strict typing with Pydantic
- ✅ Centralized error handling
- ✅ Environment-based configuration
- ✅ Structured logging

## Security

- 🔐 Passwords hashed with bcrypt (12 rounds)
- 🎫 JWT tokens with 15-minute expiry
- ✅ Input validation via Pydantic
- 🚫 SQL injection protection (SQLAlchemy ORM)
- 🔒 CORS configuration
- 📝 Request/response logging

## Production Deployment

1. Set production environment variables
2. Use PostgreSQL (not SQLite)
3. Set `DEBUG=False`
4. Use strong `JWT_SECRET_KEY`
5. Configure proper CORS origins
6. Run with uvicorn workers: `uvicorn src.main:app --workers 4`
7. Set up database backups
8. Enable HTTPS

## License

Proprietary - RetentionAI Platform
