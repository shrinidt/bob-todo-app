from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db_session, init_db, shutdown_session
from models import Todo

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for all routes
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Initialize database on first request
with app.app_context():
    init_db()


# Teardown function to remove database session
@app.teardown_appcontext
def teardown_db(exception=None):
    shutdown_session(exception)


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request'}), 400


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


# API Routes

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Get all todos."""
    try:
        todos = Todo.query.all()
        return jsonify({
            'todos': [todo.to_dict() for todo in todos]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a single todo by ID."""
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Create a new todo."""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No data provided'}), 400

        title = data.get('title', '').strip()
        description = data.get('description', '').strip() if data.get('description') else None

        # Validate title
        is_valid, error_message = Todo.validate_title(title)
        if not is_valid:
            return jsonify({'error': error_message}), 400

        # Create new todo
        new_todo = Todo(title=title, description=description)
        db_session.add(new_todo)
        db_session.commit()

        return jsonify(new_todo.to_dict()), 201
    except Exception as e:
        db_session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update an existing todo."""
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404

        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        # Update title if provided
        if 'title' in data:
            title = data['title'].strip()
            is_valid, error_message = Todo.validate_title(title)
            if not is_valid:
                return jsonify({'error': error_message}), 400
            todo.title = title

        # Update description if provided
        if 'description' in data:
            todo.description = data['description'].strip() if data['description'] else None

        # Update completed status if provided
        if 'completed' in data:
            todo.completed = bool(data['completed'])

        db_session.commit()
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        db_session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo."""
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404

        db_session.delete(todo)
        db_session.commit()

        return jsonify({'message': 'Todo deleted successfully'}), 200
    except Exception as e:
        db_session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>/toggle', methods=['PATCH'])
def toggle_todo(todo_id):
    """Toggle the completed status of a todo."""
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404

        todo.completed = not todo.completed
        db_session.commit()

        return jsonify({
            'id': todo.id,
            'completed': todo.completed
        }), 200
    except Exception as e:
        db_session.rollback()
        return jsonify({'error': str(e)}), 500


# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'message': 'Todo API is running'}), 200


# Run the application
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# Made with Bob
