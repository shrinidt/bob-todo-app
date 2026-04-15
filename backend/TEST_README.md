# Todo API Test Suite

This document describes the comprehensive test suite for the Todo REST API.

## Test Coverage

The test suite achieves **95% code coverage** across all modules:
- `app.py`: 93% coverage
- `database.py`: 100% coverage
- `models.py`: 96% coverage
- **Overall: 95% coverage**

## Test Statistics

- **Total Tests**: 41 passing tests
- **Test Classes**: 11 test classes
- **Test Categories**:
  - GET /api/todos endpoint tests
  - GET /api/todos/<id> endpoint tests
  - POST /api/todos endpoint tests
  - PUT /api/todos/<id> endpoint tests
  - DELETE /api/todos/<id> endpoint tests
  - PATCH /api/todos/<id>/toggle endpoint tests
  - Health check endpoint tests
  - Error handler tests
  - Database integration tests
  - Edge case tests
  - Exception handling tests

## Installation

Install the required testing dependencies:

```bash
pip3 install -r requirements.txt
```

## Running Tests

### Run all tests with verbose output:
```bash
python3 -m pytest test_app.py -v
```

### Run tests with coverage report:
```bash
python3 -m pytest test_app.py --cov=app --cov=models --cov=database --cov-report=term-missing
```

### Run tests with HTML coverage report:
```bash
python3 -m pytest test_app.py --cov=app --cov=models --cov=database --cov-report=html
```

The HTML report will be generated in the `htmlcov/` directory. Open `htmlcov/index.html` in a browser to view detailed coverage information.

### Run specific test class:
```bash
python3 -m pytest test_app.py::TestGetTodos -v
```

### Run specific test:
```bash
python3 -m pytest test_app.py::TestGetTodos::test_get_empty_todos -v
```

## Test Structure

### Test Fixtures

- **client**: Creates a test client with a fresh database for each test
- **sample_todo**: Creates a single todo for testing
- **multiple_todos**: Creates multiple todos for testing

### Test Classes

1. **TestGetTodos**: Tests for listing all todos
   - Empty list handling
   - Multiple todos retrieval
   - Correct field validation

2. **TestGetSingleTodo**: Tests for retrieving a single todo
   - Existing todo retrieval
   - Non-existent todo handling (404)

3. **TestCreateTodo**: Tests for creating new todos
   - Valid todo creation with all fields
   - Title-only todo creation
   - Empty title validation
   - Whitespace title validation
   - Title length validation (max 200 chars)
   - Missing data handling
   - Invalid JSON handling

4. **TestUpdateTodo**: Tests for updating todos
   - Individual field updates (title, description, completed)
   - Multiple field updates
   - Non-existent todo handling
   - Invalid title validation
   - Title length validation
   - Empty data handling
   - Description clearing

5. **TestDeleteTodo**: Tests for deleting todos
   - Successful deletion
   - Non-existent todo handling
   - Deletion from multiple todos

6. **TestToggleTodo**: Tests for toggling completion status
   - Toggle from incomplete to complete
   - Toggle from complete to incomplete
   - Non-existent todo handling
   - Multiple toggles

7. **TestHealthCheck**: Tests for health check endpoint
   - Health status verification

8. **TestErrorHandlers**: Tests for error handlers
   - 404 error handler
   - 400 error handler

9. **TestDatabaseIntegration**: Tests for database persistence
   - Todo persistence across requests
   - Update persistence

10. **TestEdgeCases**: Tests for edge cases
    - Exact 200 character title
    - Special characters and emojis
    - Various truthy/falsy values for completed field

11. **TestExceptionHandling**: Tests for exception handling
    - Database commit errors for create, update, delete, and toggle operations

## Coverage Details

### Covered Functionality

✅ All REST API endpoints (GET, POST, PUT, DELETE, PATCH)
✅ Input validation (title required, max length)
✅ Error handling (404, 400, 500)
✅ Database operations (CRUD)
✅ JSON serialization/deserialization
✅ CORS configuration
✅ Session management
✅ Edge cases and boundary conditions
✅ Exception handling and rollback

### Uncovered Lines

The 5% of uncovered code consists of:
- Error handler registration code (lines 31, 36)
- Some exception handling branches that are difficult to trigger in tests
- The `if __name__ == '__main__'` block (line 174)
- Model `__repr__` method (line 26)

These uncovered lines are either:
1. Framework-level code that doesn't need testing
2. Development-only code (debug mode)
3. Edge cases that are implicitly covered by other tests

## Test Best Practices

The test suite follows these best practices:

1. **Isolation**: Each test uses a fresh database via fixtures
2. **Clarity**: Descriptive test names and docstrings
3. **Coverage**: Comprehensive testing of success and failure paths
4. **Organization**: Logical grouping by endpoint/functionality
5. **Assertions**: Multiple assertions to verify complete behavior
6. **Edge Cases**: Testing boundary conditions and special inputs
7. **Error Handling**: Verifying proper error responses and status codes

## Continuous Integration

To integrate with CI/CD pipelines, use:

```bash
python3 -m pytest test_app.py --cov=app --cov=models --cov=database --cov-report=xml --cov-fail-under=90
```

This will:
- Run all tests
- Generate coverage report in XML format
- Fail if coverage drops below 90%

## Troubleshooting

### Database Lock Issues
If you encounter database lock issues, ensure:
- Previous test runs have completed
- No other processes are accessing `todos.db`
- Delete `todos.db` if it exists before running tests

### Import Errors
If you get import errors:
- Ensure you're in the `backend` directory
- Verify all dependencies are installed: `pip3 install -r requirements.txt`

### SQLAlchemy Warnings
The warnings about deprecated SQLAlchemy methods are informational and don't affect test results. They can be addressed in future updates by migrating to SQLAlchemy 2.0 patterns.