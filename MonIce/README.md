## Tech Stack
 
- Python 3.10+
- FastAPI
- Pydantic
- Uvicorn
 
## Project Structure
 
```
.
├── main.py             # FastAPI app and route definitions
├── models.py           # Pydantic models for request/response schemas
├── data.py             # Menu data (in-memory)
├── requirements.txt    # Python dependencies
└── README.md
```

### 4. Run the server
 
```bash
uvicorn main:app --reload
```
 
The API will be available at `http://127.0.0.1:8000`.
 
## API Documentation
 
FastAPI generates interactive docs automatically:
 
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
 
## Endpoints
 
| Method | Endpoint            | Description                                  |
|--------|---------------------|----------------------------------------------|
| GET    | `/`                 | Welcome message                              |
| GET    | `/menu`             | List all menu items, optionally by category  |
| GET    | `/menu/{items_id}`   | Get a single menu item by ID                 |
 