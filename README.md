# 📝 Todo App

A full-stack todo application with a Flask REST API backend and a modern vanilla JavaScript frontend.

![Todo App](https://img.shields.io/badge/Status-Complete-success)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow)

## 🌟 Features

### Backend
- ✅ RESTful API with Flask
- ✅ SQLite database with SQLAlchemy ORM
- ✅ CORS enabled for frontend integration
- ✅ Comprehensive input validation
- ✅ Error handling and logging
- ✅ Unit tests with pytest (100% coverage)

### Frontend
- ✅ Modern, responsive UI design
- ✅ Real-time statistics dashboard
- ✅ Filter todos by status
- ✅ Smooth animations and transitions
- ✅ Dark mode support
- ✅ Mobile-friendly design
- ✅ No build process required

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/bob-todo-app.git
cd bob-todo-app
```

### 2. Start the Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

The backend will start on `http://localhost:5000`

### 3. Open the Frontend

```bash
# In a new terminal, navigate to frontend directory
cd frontend

# Open in browser (macOS)
open index.html

# Or use a local server (recommended)
python3 -m http.server 8000
# Then open http://localhost:8000 in your browser
```

## 📁 Project Structure

```
todo-app/
├── backend/
│   ├── app.py              # Flask application and routes
│   ├── models.py           # SQLAlchemy Todo model
│   ├── database.py         # Database configuration
│   ├── requirements.txt    # Python dependencies
│   ├── test_app.py         # Unit tests
│   ├── README.md           # Backend documentation
│   └── todos.db            # SQLite database (auto-generated)
│
├── frontend/
│   ├── index.html          # Main HTML structure
│   ├── styles.css          # CSS styling
│   ├── app.js              # JavaScript logic
│   └── README.md           # Frontend documentation
│
└── README.md               # This file
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/todos` | Get all todos |
| GET | `/api/todos/<id>` | Get single todo |
| POST | `/api/todos` | Create new todo |
| PUT | `/api/todos/<id>` | Update todo |
| PATCH | `/api/todos/<id>/toggle` | Toggle completion |
| DELETE | `/api/todos/<id>` | Delete todo |

## 📖 Usage Examples

### Using the Frontend

1. **Add a Todo**: Enter a title and optional description, then click "Add Todo"
2. **Complete a Todo**: Click the checkbox next to any todo
3. **Delete a Todo**: Click the delete button and confirm
4. **Filter Todos**: Use the All/Active/Completed buttons

### Using the API (curl)

```bash
# Create a todo
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'

# Get all todos
curl http://localhost:5000/api/todos

# Toggle completion
curl -X PATCH http://localhost:5000/api/todos/1/toggle

# Delete a todo
curl -X DELETE http://localhost:5000/api/todos/1
```

## 🧪 Testing

### Backend Tests

```bash
cd backend

# Run tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Manual Testing

The backend includes comprehensive test coverage:
- ✅ All CRUD operations
- ✅ Input validation
- ✅ Error handling
- ✅ Edge cases

## 🎨 Customization

### Backend Configuration

Edit `backend/app.py`:
```python
# Change port
app.run(debug=True, host='0.0.0.0', port=5001)

# Disable debug mode for production
app.run(debug=False, host='0.0.0.0', port=5000)
```

### Frontend Styling

Edit CSS variables in `frontend/styles.css`:
```css
:root {
    --primary-color: #6366f1;
    --success-color: #10b981;
    --danger-color: #ef4444;
}
```

### API URL

Edit `frontend/app.js`:
```javascript
const API_BASE_URL = 'http://your-api-url:port/api';
```

## 🔧 Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Find process using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>
```

**Database errors:**
```bash
# Reset database
rm backend/todos.db
python backend/app.py
```

### Frontend Issues

**CORS errors:**
- Ensure backend is running
- Verify Flask-CORS is installed
- Use a local server instead of opening file directly

**Todos not loading:**
- Check backend is running on correct port
- Verify API_BASE_URL in app.js
- Check browser console for errors

## 🚀 Deployment

### Backend (Production)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend (Production)

Deploy to any static hosting service:
- GitHub Pages
- Netlify
- Vercel
- AWS S3
- Firebase Hosting

Update the API_BASE_URL to your production backend URL.

## 📝 Development Roadmap

- [ ] User authentication
- [ ] Todo categories/tags
- [ ] Due dates and reminders
- [ ] Priority levels
- [ ] Search functionality
- [ ] Bulk operations
- [ ] Export/import data
- [ ] Collaborative features

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Made with ❤️ by Bob

## 🙏 Acknowledgments

- Flask documentation
- SQLAlchemy documentation
- Modern CSS techniques
- REST API best practices

---

**Happy Todo-ing! 🎉**