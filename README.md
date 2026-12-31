# AI Model Explorer API

A beginner-friendly REST API for exploring and managing a catalog of AI models. Built with FastAPI and Pydantic, the project implements CRUD operations, searching, filtering, sorting, request validation, and JSON-based persistence.

## Live Deployment

The AI Model Explorer API is deployed on Render.

- Live API: https://ai-model-explorer-api.onrender.com/
- Swagger UI: https://ai-model-explorer-api.onrender.com/docs
- ReDoc: https://ai-model-explorer-api.onrender.com/redoc

## Features

- Create, retrieve, replace, partially update, and delete AI model records.
- Search model names using case-insensitive partial matching.
- Filter models by provider, task, local support, and maximum parameter count.
- Sort models by parameter count in ascending or descending order.
- Count the total number of records.
- Validate inputs and return meaningful HTTP status codes.
- Explore and test the API through interactive Swagger UI.


## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python 3.12 | Programming language |
| FastAPI | REST API framework |
| Pydantic | Request and response validation |
| Uvicorn | ASGI server |
| uv | Dependency and virtual environment management |
| JSON | Local data persistence |

## Project Structure

```text
AI-Model-Explorer-API/
├── api/
│   ├── __init__.py
│   └── routes.py       # CRUD and search endpoints using APIRouter
├── schemas/
│   ├── __init__.py
│   └── models.py       # Pydantic request and response schemas
├── storage/
│   ├── __init__.py
│   ├── database.py     # JSON loading and saving
│   └── ai_models.json  # Sample model catalog
├── main.py             # FastAPI entry point; includes the API router
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Architecture

The application groups endpoints in `api/routes.py` using `APIRouter`. The main FastAPI application registers those endpoints with `app.include_router(router)`. Pydantic schemas are kept separate from route logic, and JSON persistence is managed by the storage package.

## Getting Started

Install Python and [uv](https://docs.astral.sh/uv/), then clone or download this repository and open a terminal in the project directory.

Install the locked dependencies:

```bash
uv sync
```

Run the development server:

```bash
uv run uvicorn main:app --reload
```

Open the following URLs in your browser:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/models` | List and filter models |
| GET | `/models/count` | Get the total number of models |
| GET | `/models/{model_id}` | Retrieve a model by ID |
| GET | `/search?name=atlas` | Search models by name |
| GET | `/sort?order=asc` | Sort by parameter count |
| POST | `/create` | Create a model |
| PUT | `/models/{model_id}` | Replace an existing model |
| PATCH | `/models/{model_id}` | Update selected fields |
| DELETE | `/models/{model_id}` | Delete a model |

### Filtering

The `GET /models` endpoint accepts optional query parameters:

| Parameter | Type | Description |
| --- | --- | --- |
| `provider` | string | Model provider |
| `task` | string | AI task |
| `supports_local` | boolean | Whether the model supports local execution |
| `max_parameters` | number | Maximum parameter count, in billions |

Example request:

```http
GET /models?task=text-generation&supports_local=true&max_parameters=7
```

### Creating a Model

Send a POST request to `/create` with a JSON body such as:

```json
{
  "model_id": 201,
  "name": "Atlas Demo",
  "provider": "Northstar Labs",
  "task": "text-generation",
  "parameters_b": 7,
  "supports_local": true,
  "context_window": 8192
}
```

Use a model ID that does not already exist.

### Updating a Model

PUT replaces a complete model record. PATCH updates only the supplied non-null fields.

For example, send the following body to `PATCH /models/201`:

```json
{
  "context_window": 16384,
  "supports_local": false
}
```

## HTTP Status Codes

| Code | Meaning |
| --- | --- |
| 200 | Successful retrieval, update, or deletion |
| 201 | Resource created successfully |
| 400 | Invalid request, such as mismatched IDs or invalid sort order |
| 404 | Requested model not found |
| 409 | Model ID already exists |
| 422 | Request validation failed |

## What I Learned

- Designing RESTful endpoints with HTTP methods, path parameters, and query parameters.
- Validating API requests and responses using Pydantic.
- Implementing CRUD operations and storing data in a JSON file.
- Handling API errors using HTTP status codes and exceptions.
- Using optional fields and partial updates with Pydantic.
- Organizing a modular FastAPI application using APIRouter and Python packages.
- Managing dependencies with uv and testing APIs in Swagger UI.

## Limitations and Future Improvements

The catalog contains fictional sample model records for learning purposes. This project does not run or train AI models. JSON persistence is intentionally used for a small, single-user learning project; it is not designed for concurrent production writes.

Possible future improvements include database integration, authentication, pagination, automated tests, and deployment.

---
Built as part of my AI Engineering learning journey.
