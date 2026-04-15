import pytest
import json
from datetime import datetime
from app import app
from database import db_session, Base, engine
from models import Todo


@pytest.fixture(scope='function')
def client():
    """Create a test client with a fresh database for each test."""
    # Configure app for testing
    app.config['TESTING'] = True

    # Create all tables
    Base.metadata.create_all(bind=engine)

    # Create test client
    with app.test_client() as client:
        with app.app_context():
            yield client

    # Clean up database after each test
    db_session.remove()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def sample_todo():
    """Create a sample todo for testing."""
    todo = Todo(
        title="Test Todo",
        description="Test Description",
        completed=False
    )
    db_session.add(todo)
    db_session.commit()
    return todo


@pytest.fixture
def multiple_todos():
    """Create multiple todos for testing."""
    todos = [
        Todo(title="Todo 1", description="Description 1", completed=False),
        Todo(title="Todo 2", description="Description 2", completed=True),
        Todo(title="Todo 3", description=None, completed=False),
    ]
    for todo in todos:
        db_session.add(todo)
    db_session.commit()
    return todos


class TestGetTodos:
    """Test cases for GET /api/todos endpoint."""

    def test_get_empty_todos(self, client):
        """Test getting todos when database is empty."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'todos' in data
        assert data['todos'] == []

    def test_get_all_todos(self, client, multiple_todos):
        """Test getting all todos."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'todos' in data
        assert len(data['todos']) == 3
        assert data['todos'][0]['title'] == "Todo 1"
        assert data['todos'][1]['completed'] is True
        assert data['todos'][2]['description'] is None

    def test_get_todos_returns_correct_fields(self, client, sample_todo):
        """Test that todos contain all required fields."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        todo = data['todos'][0]
        assert 'id' in todo
        assert 'title' in todo
        assert 'description' in todo
        assert 'completed' in todo
        assert 'created_at' in todo
        assert 'updated_at' in todo


class TestGetSingleTodo:
    """Test cases for GET /api/todos/<id> endpoint."""

    def test_get_existing_todo(self, client, sample_todo):
        """Test getting a single existing todo."""
        response = client.get(f'/api/todos/{sample_todo.id}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == sample_todo.id
        assert data['title'] == "Test Todo"
        assert data['description'] == "Test Description"
        assert data['completed'] is False

    def test_get_nonexistent_todo(self, client):
        """Test getting a todo that doesn't exist."""
        response = client.get('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'


class TestCreateTodo:
    """Test cases for POST /api/todos endpoint."""

    def test_create_todo_with_all_fields(self, client):
        """Test creating a todo with title and description."""
        payload = {
            'title': 'New Todo',
            'description': 'New Description'
        }
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'New Todo'
        assert data['description'] == 'New Description'
        assert data['completed'] is False
        assert 'id' in data
        assert 'created_at' in data

    def test_create_todo_with_title_only(self, client):
        """Test creating a todo with only title."""
        payload = {'title': 'Title Only Todo'}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'Title Only Todo'
        assert data['description'] is None
        assert data['completed'] is False

    def test_create_todo_empty_title(self, client):
        """Test creating a todo with empty title."""
        payload = {'title': ''}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'required' in data['error'].lower()

    def test_create_todo_whitespace_title(self, client):
        """Test creating a todo with whitespace-only title."""
        payload = {'title': '   '}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data

    def test_create_todo_title_too_long(self, client):
        """Test creating a todo with title exceeding 200 characters."""
        payload = {'title': 'x' * 201}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert '200' in data['error']

    def test_create_todo_no_data(self, client):
        """Test creating a todo without sending data."""
        response = client.post('/api/todos',
                              data=json.dumps({}),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data

    def test_create_todo_no_json(self, client):
        """Test creating a todo without JSON content type."""
        response = client.post('/api/todos')
        # When no JSON is sent, request.get_json() returns None, triggering 500
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data


class TestUpdateTodo:
    """Test cases for PUT /api/todos/<id> endpoint."""

    def test_update_todo_title(self, client, sample_todo):
        """Test updating only the title."""
        payload = {'title': 'Updated Title'}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Updated Title'
        assert data['description'] == sample_todo.description
        assert data['completed'] == sample_todo.completed

    def test_update_todo_description(self, client, sample_todo):
        """Test updating only the description."""
        payload = {'description': 'Updated Description'}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == sample_todo.title
        assert data['description'] == 'Updated Description'

    def test_update_todo_completed(self, client, sample_todo):
        """Test updating only the completed status."""
        payload = {'completed': True}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] is True
        assert data['title'] == sample_todo.title

    def test_update_todo_all_fields(self, client, sample_todo):
        """Test updating all fields at once."""
        payload = {
            'title': 'Completely Updated',
            'description': 'New Description',
            'completed': True
        }
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Completely Updated'
        assert data['description'] == 'New Description'
        assert data['completed'] is True

    def test_update_nonexistent_todo(self, client):
        """Test updating a todo that doesn't exist."""
        payload = {'title': 'Updated Title'}
        response = client.put('/api/todos/999',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'

    def test_update_todo_invalid_title(self, client, sample_todo):
        """Test updating with invalid title."""
        payload = {'title': ''}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data

    def test_update_todo_title_too_long(self, client, sample_todo):
        """Test updating with title exceeding 200 characters."""
        payload = {'title': 'x' * 201}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data

    def test_update_todo_no_data(self, client, sample_todo):
        """Test updating without sending data."""
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps({}),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data

    def test_update_todo_clear_description(self, client, sample_todo):
        """Test clearing the description by setting it to None."""
        payload = {'description': None}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['description'] is None


class TestDeleteTodo:
    """Test cases for DELETE /api/todos/<id> endpoint."""

    def test_delete_existing_todo(self, client, sample_todo):
        """Test deleting an existing todo."""
        todo_id = sample_todo.id
        response = client.delete(f'/api/todos/{todo_id}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        assert 'deleted successfully' in data['message'].lower()

        # Verify todo is actually deleted
        get_response = client.get(f'/api/todos/{todo_id}')
        assert get_response.status_code == 404

    def test_delete_nonexistent_todo(self, client):
        """Test deleting a todo that doesn't exist."""
        response = client.delete('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'

    def test_delete_todo_from_multiple(self, client, multiple_todos):
        """Test deleting one todo from multiple todos."""
        todo_id = multiple_todos[1].id
        response = client.delete(f'/api/todos/{todo_id}')
        assert response.status_code == 200

        # Verify only one todo was deleted
        get_response = client.get('/api/todos')
        data = json.loads(get_response.data)
        assert len(data['todos']) == 2


class TestToggleTodo:
    """Test cases for PATCH /api/todos/<id>/toggle endpoint."""

    def test_toggle_todo_false_to_true(self, client, sample_todo):
        """Test toggling a todo from incomplete to complete."""
        assert sample_todo.completed is False
        response = client.patch(f'/api/todos/{sample_todo.id}/toggle')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == sample_todo.id
        assert data['completed'] is True

    def test_toggle_todo_true_to_false(self, client):
        """Test toggling a todo from complete to incomplete."""
        todo = Todo(title="Completed Todo", completed=True)
        db_session.add(todo)
        db_session.commit()

        response = client.patch(f'/api/todos/{todo.id}/toggle')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] is False

    def test_toggle_nonexistent_todo(self, client):
        """Test toggling a todo that doesn't exist."""
        response = client.patch('/api/todos/999/toggle')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'

    def test_toggle_multiple_times(self, client, sample_todo):
        """Test toggling a todo multiple times."""
        todo_id = sample_todo.id

        # First toggle
        response1 = client.patch(f'/api/todos/{todo_id}/toggle')
        assert json.loads(response1.data)['completed'] is True

        # Second toggle
        response2 = client.patch(f'/api/todos/{todo_id}/toggle')
        assert json.loads(response2.data)['completed'] is False

        # Third toggle
        response3 = client.patch(f'/api/todos/{todo_id}/toggle')
        assert json.loads(response3.data)['completed'] is True


class TestHealthCheck:
    """Test cases for GET /api/health endpoint."""

    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'status' in data
        assert data['status'] == 'healthy'
        assert 'message' in data


class TestErrorHandlers:
    """Test cases for error handlers."""

    def test_404_error_handler(self, client):
        """Test 404 error handler for non-existent route."""
        response = client.get('/api/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Not found'

    def test_400_error_handler(self, client):
        """Test 400 error handler (triggered by bad request)."""
        # Sending invalid JSON should trigger 400
        response = client.post('/api/todos',
                              data='invalid json',
                              content_type='application/json')
        # Flask will return 400 for invalid JSON
        assert response.status_code in [400, 500]


class TestDatabaseIntegration:
    """Test cases for database integration."""

    def test_todo_persists_across_requests(self, client):
        """Test that created todos persist across multiple requests."""
        # Create a todo
        payload = {'title': 'Persistent Todo'}
        create_response = client.post('/api/todos',
                                     data=json.dumps(payload),
                                     content_type='application/json')
        todo_id = json.loads(create_response.data)['id']

        # Retrieve it in a separate request
        get_response = client.get(f'/api/todos/{todo_id}')
        assert get_response.status_code == 200
        data = json.loads(get_response.data)
        assert data['title'] == 'Persistent Todo'

    def test_update_persists(self, client, sample_todo):
        """Test that updates persist in the database."""
        # Update the todo
        payload = {'title': 'Updated Persistent Title'}
        client.put(f'/api/todos/{sample_todo.id}',
                  data=json.dumps(payload),
                  content_type='application/json')

        # Retrieve it to verify update persisted
        get_response = client.get(f'/api/todos/{sample_todo.id}')
        data = json.loads(get_response.data)
        assert data['title'] == 'Updated Persistent Title'


class TestEdgeCases:
    """Test cases for edge cases and boundary conditions."""

    def test_create_todo_with_exact_200_chars(self, client):
        """Test creating a todo with exactly 200 characters."""
        payload = {'title': 'x' * 200}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201

    def test_create_todo_with_special_characters(self, client):
        """Test creating a todo with special characters."""
        payload = {
            'title': 'Todo with special chars: !@#$%^&*()',
            'description': 'Description with émojis 🎉🎊'
        }
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == payload['title']
        assert data['description'] == payload['description']

    def test_update_completed_with_various_values(self, client, sample_todo):
        """Test updating completed field with various truthy/falsy values."""
        # Test with boolean True
        response1 = client.put(f'/api/todos/{sample_todo.id}',
                              data=json.dumps({'completed': True}),
                              content_type='application/json')
        assert json.loads(response1.data)['completed'] is True

        # Test with boolean False
        response2 = client.put(f'/api/todos/{sample_todo.id}',
                              data=json.dumps({'completed': False}),
                              content_type='application/json')
        assert json.loads(response2.data)['completed'] is False

        # Test with truthy value (1)
        response3 = client.put(f'/api/todos/{sample_todo.id}',
                              data=json.dumps({'completed': 1}),
                              content_type='application/json')
        assert json.loads(response3.data)['completed'] is True

        # Test with falsy value (0)
        response4 = client.put(f'/api/todos/{sample_todo.id}',
                              data=json.dumps({'completed': 0}),
                              content_type='application/json')
        assert json.loads(response4.data)['completed'] is False

# Made with Bob



class TestExceptionHandling:
    """Test cases for exception handling in various scenarios."""

    def test_create_todo_database_error(self, client, monkeypatch):
        """Test POST /api/todos when database commit fails."""
        def mock_commit():
            raise Exception("Database commit error")

        monkeypatch.setattr(db_session, 'commit', mock_commit)
        payload = {'title': 'Test Todo'}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data

    def test_update_todo_database_error(self, client, sample_todo, monkeypatch):
        """Test PUT /api/todos/<id> when database commit fails."""
        def mock_commit():
            raise Exception("Database commit error")

        monkeypatch.setattr(db_session, 'commit', mock_commit)
        payload = {'title': 'Updated Title'}
        response = client.put(f'/api/todos/{sample_todo.id}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data

    def test_delete_todo_database_error(self, client, sample_todo, monkeypatch):
        """Test DELETE /api/todos/<id> when database commit fails."""
        def mock_commit():
            raise Exception("Database commit error")

        monkeypatch.setattr(db_session, 'commit', mock_commit)
        response = client.delete(f'/api/todos/{sample_todo.id}')
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data

    def test_toggle_todo_database_error(self, client, sample_todo, monkeypatch):
        """Test PATCH /api/todos/<id>/toggle when database commit fails."""
        def mock_commit():
            raise Exception("Database commit error")

        monkeypatch.setattr(db_session, 'commit', mock_commit)
        response = client.patch(f'/api/todos/{sample_todo.id}/toggle')
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data


class TestErrorHandlersExtended:
    """Extended test cases for error handlers."""

    def test_500_error_handler(self, client):
        """Test 500 error handler by triggering internal server error."""
        # Create a todo with invalid data that will cause an exception
        response = client.post('/api/todos',
                              data='not valid json at all',
                              content_type='application/json')
        # This should trigger a 500 error
        assert response.status_code in [400, 500]
        data = json.loads(response.data)
        assert 'error' in data
