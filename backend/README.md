# Todo App - Flask Backend

A RESTful API backend for a todo application built with Flask and SQLAlchemy.

## Features

- ✅ Create, read, update, and delete todos
- ✅ Toggle todo completion status
- ✅ SQLite database with SQLAlchemy ORM
- ✅ CORS enabled for frontend integration
- ✅ RESTful API design
- ✅ Input validation and error handling

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. **Navigate to the backend directory:**
   ```bash
   cd todo-app/backend
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**

   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

   On Windows:
   ```bash
   venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Make sure your virtual environment is activated**

2. **Run the Flask application:**
   ```bash
   python app.py
   ```

3. **The API will be available at:**
   ```
   http://localhost:5000
   ```

## API Endpoints

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### 1. Health Check
```http
GET /api/health
```
Returns the API status.

**Response:**
```json
{
  "status": "healthy",
  "message": "Todo API is running"
}
```

#### 2. Get All Todos
```http
GET /api/todos
```
Retrieve all todo items.

**Response:**
```json
{
  "todos": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-04-15T10:30:00",
      "updated_at": "2026-04-15T10:30:00"
    }
  ]
}
```

#### 3. Get Single Todo
```http
GET /api/todos/<id>
```
Retrieve a specific todo by ID.

**Response:**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-04-15T10:30:00",
  "updated_at": "2026-04-15T10:30:00"
}
```

#### 4. Create Todo
```http
POST /api/todos
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-04-15T10:30:00",
  "updated_at": "2026-04-15T10:30:00"
}
```

#### 5. Update Todo
```http
PUT /api/todos/<id>
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries and cook",
  "description": "Milk, eggs, bread, chicken",
  "completed": true
}
```

**Response:** `200 OK`

#### 6. Delete Todo
```http
DELETE /api/todos/<id>
```

**Response:** `200 OK`
```json
{
  "message": "Todo deleted successfully"
}
```

#### 7. Toggle Todo Completion
```http
PATCH /api/todos/<id>/toggle
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "completed": true
}
```

## Project Structure

```
backend/
├── app.py              # Main Flask application with routes
├── models.py           # SQLAlchemy Todo model
├── database.py         # Database configuration and initialization
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Database

The application uses SQLite as the database, which is created automatically when you first run the application. The database file (`todos.db`) will be created in the backend directory.

### Database Schema

**todos table:**
- `id` (INTEGER, PRIMARY KEY) - Auto-incrementing unique identifier
- `title` (VARCHAR(200), NOT NULL) - Todo title
- `description` (TEXT, NULLABLE) - Optional description
- `completed` (BOOLEAN, DEFAULT FALSE) - Completion status
- `created_at` (TIMESTAMP) - Creation timestamp
- `updated_at` (TIMESTAMP) - Last update timestamp

## Testing the API

### Using curl

**Create a todo:**
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Todo", "description": "This is a test"}'
```

**Get all todos:**
```bash
curl http://localhost:5000/api/todos
```

**Toggle completion:**
```bash
curl -X PATCH http://localhost:5000/api/todos/1/toggle
```

### Using Postman or Thunder Client

1. Import the API endpoints
2. Set the base URL to `http://localhost:5000/api`
3. Test each endpoint with sample data

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK` - Successful GET, PUT, DELETE, PATCH
- `201 Created` - Successful POST
- `400 Bad Request` - Invalid input data
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

Error responses include a JSON object with an error message:
```json
{
  "error": "Error message here"
}
```

## Development

### Adding New Features

1. Update `models.py` if database changes are needed
2. Add new routes in `app.py`
3. Test the new endpoints
4. Update this README

### Database Reset

To reset the database, simply delete the `todos.db` file and restart the application:
```bash
rm todos.db
python app.py
```

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Import Errors
Make sure your virtual environment is activated and all dependencies are installed:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Database Errors
If you encounter database errors, try resetting the database by deleting `todos.db` and restarting the application.

## Production Deployment

For production deployment:

1. Set `debug=False` in `app.py`
2. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```
3. Consider using PostgreSQL instead of SQLite
4. Set up proper environment variables
5. Enable HTTPS
6. Configure CORS for specific origins

## License

This project is open source and available for educational purposes.