# RetentionAI - SaaS Churn Analytics Platform

Production-grade SaaS platform for predicting user churn and monitoring retention metrics.

## 🚀 Features

- 🔐 **JWT Authentication** - Secure user registration and login
- 🤖 **ML-Powered Predictions** - Scikit-learn based churn prediction
- 📊 **Batch Processing** - Predict churn for up to 1000 users at once
- 📈 **Analytics Dashboard** - Real-time churn risk monitoring (coming soon)
- 🗄️ **PostgreSQL Database** - Robust data storage
- 🐳 **Docker Support** - Easy deployment
- ✅ **85%+ Test Coverage** - Comprehensive testing

## 🛠️ Tech Stack

### Backend
- FastAPI - Modern Python web framework
- SQLAlchemy - ORM for database operations
- PostgreSQL - Production database
- Scikit-learn - Machine learning
- Pydantic - Data validation
- PyJWT - JWT authentication
- Alembic - Database migrations

### Frontend (Coming Soon)
- React + TypeScript
- Vite - Build tool
- Chart.js - Data visualization
- React Query - API state management

## 📁 Project Structure

```
RetentionAI/
├── backend/              # FastAPI backend
│   ├── src/
│   │   ├── api/         # Route handlers
│   │   ├── services/    # Business logic
│   │   ├── models/      # Database models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── ml/          # ML model management
│   │   ├── core/        # Config, security, logging
│   │   └── db/          # Database session
│   ├── tests/           # Test suite
│   ├── alembic/         # Database migrations
│   └── Dockerfile
├── frontend/            # React frontend (coming soon)
├── docker-compose.yml   # Local development
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)
- Node.js 18+ (for frontend, coming soon)

### Using Docker Compose (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ZensarProject
   ```

2. **Start services**:
   ```bash
   docker-compose up --build
   ```

3. **Access the API**:
   - API: http://localhost:8000
   - Interactive API docs: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

### Local Development (Backend)

1. **Navigate to backend**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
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

5. **Start PostgreSQL** (or use Docker):
   ```bash
   docker run -d -p 5432:5432 \
     -e POSTGRES_USER=retentionai_user \
     -e POSTGRES_PASSWORD=changeme123 \
     -e POSTGRES_DB=retentionai \
     postgres:15-alpine
   ```

6. **Run migrations**:
   ```bash
   alembic upgrade head
   ```

7. **Start server**:
   ```bash
   uvicorn src.main:app --reload
   ```

## 📚 API Documentation

### Authentication Endpoints

**Register User**
```bash
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123",
  "full_name": "John Doe"
}
```

**Login**
```bash
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

**Get Current User**
```bash
GET /api/v1/auth/me
Authorization: Bearer <token>
```

### Prediction Endpoints

**Predict Single User Churn**
```bash
POST /api/v1/predict/churn
Authorization: Bearer <token>
Content-Type: application/json

{
  "external_user_id": "usr_123",
  "login_frequency": 2.5,
  "feature_usage_count": 3,
  "support_tickets": 1,
  "last_login_days_ago": 14,
  "account_age_days": 180,
  "subscription_tier": "basic",
  "payment_failures": 0
}
```

**Batch Prediction**
```bash
POST /api/v1/predict/churn/batch
Authorization: Bearer <token>
Content-Type: application/json

{
  "users": [
    {
      "external_user_id": "usr_123",
      "login_frequency": 2.5,
      ...
    },
    ...
  ]
}
```

### Interactive Documentation

Visit `http://localhost:8000/docs` for full interactive API documentation with Swagger UI.

## 🧪 Testing

```bash
cd backend

# Run all tests with coverage
pytest

# Run specific test file
pytest tests/test_auth_service.py

# Generate HTML coverage report
pytest --cov=src --cov-report=html
```

## 🏗️ Architecture

### Layered Architecture

1. **API Layer** - HTTP request handling, route definitions
2. **Service Layer** - Business logic, no HTTP awareness
3. **Data Layer** - Database models and queries
4. **ML Layer** - Model loading and predictions

### Key Principles

- ✅ Dependency injection for testability
- ✅ Single responsibility principle
- ✅ Strict typing with Pydantic
- ✅ Centralized error handling
- ✅ Environment-based configuration
- ✅ Structured logging

## 🔒 Security

- Passwords hashed with bcrypt (12 rounds)
- JWT tokens with 15-minute expiry
- Input validation via Pydantic
- SQL injection protection (SQLAlchemy ORM)
- CORS configuration
- Request/response logging

## 🚀 Deployment

### Production Checklist

- [ ] Set strong `JWT_SECRET_KEY` (min 32 characters)
- [ ] Configure production database URL
- [ ] Set `DEBUG=False`
- [ ] Configure proper CORS origins
- [ ] Enable HTTPS
- [ ] Set up database backups
- [ ] Configure monitoring/logging
- [ ] Run with multiple uvicorn workers

### Environment Variables

See `backend/.env.example` for required environment variables.

## 📄 License

Proprietary - RetentionAI Platform

## 🤝 Contributing

This is a private project. Contact the team for contribution guidelines.

## 📞 Support

For issues or questions, contact the development team.
