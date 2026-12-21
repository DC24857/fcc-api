<div align="center">

# 📦 Product Inventory API

API REST de gestión de inventario con FastAPI + SQLite: CRUD, paginación, validación y pruebas.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white) ![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat&logo=pytest&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[![Part of DC's portfolio](https://img.shields.io/badge/Portfolio-DC24857-181717?style=flat&logo=github)](https://github.com/DC24857)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/david-c-273b7458/)

</div>

---

A REST API for managing product inventory built with **FastAPI** and **SQLite**.

## Features

- **CRUD Operations**: Create, Read, Update, Delete products
- **Data Validation**: Pydantic models with comprehensive validation
- **Error Handling**: Proper HTTP status codes and error messages
- **Pagination**: List products with skip/limit parameters
- **Health Check**: Simple endpoint for monitoring
- **Auto-generated Documentation**: Swagger UI and ReDoc
- **Tests**: Comprehensive test suite with pytest

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database (file-based)
- **Pydantic** - Data validation using Python type hints
- **Pytest** - Testing framework

## Project Structure

```
fcc/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application and routes
│   ├── database.py       # Database configuration
│   ├── models.py         # SQLAlchemy models
│   ├── schemas.py        # Pydantic schemas
│   └── crud.py           # Database operations
├── tests/
│   ├── __init__.py
│   ├── conftest.py       # Pytest fixtures
│   └── test_products.py  # Test cases
├── requirements.txt      # Python dependencies
└── README.md
```

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Development Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Production Server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/products/` | Create a new product |
| GET | `/products/` | List all products (with pagination) |
| GET | `/products/{id}` | Get a single product by ID |
| PUT | `/products/{id}` | Update a product |
| DELETE | `/products/{id}` | Delete a product |

### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Check API health |

### Request/Response Examples

#### Create Product

**POST** `/products/`

```json
{
  "name": "Laptop",
  "description": "High-performance laptop",
  "price": 999.99,
  "quantity": 10
}
```

**Response** (201 Created)

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop",
  "price": 999.99,
  "quantity": 10,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null
}
```

#### List Products

**GET** `/products/?skip=0&limit=10`

**Response** (200 OK)

```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "quantity": 10,
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": null
  }
]
```

#### Get Product

**GET** `/products/1`

**Response** (200 OK)

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop",
  "price": 999.99,
  "quantity": 10,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null
}
```

#### Update Product

**PUT** `/products/1`

```json
{
  "price": 899.99,
  "quantity": 15
}
```

**Response** (200 OK)

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop",
  "price": 899.99,
  "quantity": 15,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T11:00:00Z"
}
```

#### Delete Product

**DELETE** `/products/1`

**Response** (204 No Content)

## Validation Rules

| Field | Rules |
|-------|-------|
| name | Required, 1-100 characters, cannot be empty/whitespace |
| description | Optional, max 500 characters |
| price | Required, must be > 0 |
| quantity | Required, must be >= 0 |

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error description"
}
```

Common status codes:
- `200` - Success
- `201` - Created
- `204` - No Content (successful deletion)
- `400` - Bad Request (business logic error)
- `404` - Not Found
- `422` - Validation Error

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_products.py
```

## Database

The application uses SQLite by default. The database file (`inventory.db`) is created automatically on first run.

For testing, a separate test database (`test_inventory.db`) is used and cleaned up after each test.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| DATABASE_URL | sqlite:///./inventory.db | Database connection string |

## License

MIT
---

<div align="center">

<sub>Parte de mi portafolio · [Ver más proyectos](https://github.com/DC24857) · [LinkedIn](https://www.linkedin.com/in/david-c-273b7458/)</sub>

</div>
