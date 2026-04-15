// ============================================================================
// API CONFIGURATION
// ============================================================================
// This constant stores the base URL for our backend API server.
// All API requests will be made to endpoints that start with this URL.
// Example: To get all todos, we'll call: http://localhost:5000/api/todos
const API_BASE_URL = 'http://localhost:5000/api';

// ============================================================================
// STATE MANAGEMENT
// ============================================================================
// In JavaScript applications, "state" refers to data that can change over time.
// We store our application's state in these variables so we can track and update
// the current status of our todo list.

// This array holds all todo items fetched from the server.
// Each todo is an object with properties like: id, title, description, completed, created_at
let todos = [];

// This tracks which filter is currently active: 'all', 'active', or 'completed'
// It determines which todos are displayed to the user
let currentFilter = 'all';

// ============================================================================
// DOM ELEMENT REFERENCES
// ============================================================================
// The DOM (Document Object Model) represents the HTML structure of our page.
// We store references to HTML elements here so we can easily manipulate them later.
// This is more efficient than searching for elements every time we need them.

const todoTitleInput = document.getElementById('todoTitle');           // Input field for todo title
const todoDescriptionInput = document.getElementById('todoDescription'); // Input field for todo description
const addTodoBtn = document.getElementById('addTodoBtn');               // Button to add new todos
const todoList = document.getElementById('todoList');                   // Container that displays all todos
const emptyState = document.getElementById('emptyState');               // Message shown when no todos exist
const loadingState = document.getElementById('loadingState');           // Loading spinner/message
const errorMessage = document.getElementById('errorMessage');           // Error message container
const errorText = document.getElementById('errorText');                 // Text content of error message
const totalCount = document.getElementById('totalCount');               // Display total number of todos
const activeCount = document.getElementById('activeCount');             // Display number of active todos
const completedCount = document.getElementById('completedCount');       // Display number of completed todos
const filterBtns = document.querySelectorAll('.filter-btn');            // All filter buttons (All, Active, Completed)

// ============================================================================
// APPLICATION INITIALIZATION
// ============================================================================
// This event listener waits for the HTML document to be fully loaded before
// running our initialization code. This ensures all DOM elements exist before
// we try to access them.
document.addEventListener('DOMContentLoaded', () => {
    // Load todos from the server when the page first loads
    loadTodos();
    // Set up all event listeners (button clicks, keyboard events, etc.)
    setupEventListeners();
});

// ============================================================================
// EVENT LISTENER SETUP
// ============================================================================
/**
 * PURPOSE: This function sets up all the interactive elements on the page.
 * Event listeners "listen" for user actions (clicks, key presses) and respond
 * by calling the appropriate functions.
 *
 * WHY SEPARATE FUNCTION: Keeping event listener setup in one place makes the
 * code more organized and easier to maintain.
 */
function setupEventListeners() {
    // When the "Add Todo" button is clicked, call handleAddTodo function
    addTodoBtn.addEventListener('click', handleAddTodo);

    // Allow users to press Enter key in the title input to add a todo
    // This improves user experience by providing a keyboard shortcut
    todoTitleInput.addEventListener('keypress', (e) => {
        // Check if Enter key was pressed (without Shift key)
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault(); // Prevent default Enter key behavior (like form submission)
            handleAddTodo();    // Add the todo
        }
    });

    // Set up click handlers for filter buttons (All, Active, Completed)
    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            // Update the current filter based on which button was clicked
            // The data-filter attribute in HTML tells us which filter this button represents
            currentFilter = btn.dataset.filter;

            // Remove 'active' class from all buttons (visual styling)
            filterBtns.forEach(b => b.classList.remove('active'));

            // Add 'active' class to the clicked button (highlights it)
            btn.classList.add('active');

            // Re-render the todo list with the new filter applied
            renderTodos();
        });
    });
}

// ============================================================================
// API FUNCTIONS - COMMUNICATING WITH THE BACKEND SERVER
// ============================================================================
// These functions handle all communication with our backend server.
// They use the Fetch API to make HTTP requests and async/await to handle
// the asynchronous nature of network requests.

/**
 * CORE API REQUEST FUNCTION
 *
 * PURPOSE: This is a reusable function that handles all API requests to our backend.
 * Instead of repeating the same fetch code in every function, we centralize it here.
 *
 * WHY ASYNC/AWAIT:
 * Network requests take time - we don't know exactly when the server will respond.
 * Using 'async/await' allows us to write asynchronous code that looks synchronous,
 * making it much easier to read and understand.
 *
 * - 'async' keyword: Marks this function as asynchronous, meaning it returns a Promise
 * - 'await' keyword: Pauses execution until the Promise resolves (server responds)
 *
 * Without async/await, we'd need complex callback chains or .then() chains that are
 * harder to read and maintain.
 *
 * HOW IT WORKS:
 * 1. Makes an HTTP request to the server using fetch()
 * 2. Waits for the server's response
 * 3. Checks if the response was successful
 * 4. Returns the parsed JSON data
 * 5. If anything goes wrong, catches and handles the error
 *
 * @param {string} endpoint - The API endpoint to call (e.g., '/todos', '/todos/1')
 * @param {object} options - Additional options like method, body, headers
 * @returns {Promise} - Returns a Promise that resolves to the response data
 */
async function apiRequest(endpoint, options = {}) {
    // TRY-CATCH BLOCK: This is our error handling mechanism
    // 'try' block: Contains code that might fail (network errors, server errors, etc.)
    // 'catch' block: Runs if any error occurs in the try block
    try {
        // MAKING THE HTTP REQUEST
        // fetch() is a built-in JavaScript function for making HTTP requests
        // 'await' pauses here until the server responds
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                // Tell the server we're sending JSON data
                'Content-Type': 'application/json',
                // Spread operator (...) allows adding custom headers from options
                ...options.headers,
            },
            // Spread operator includes all other options (method, body, etc.)
            ...options,
        });

        // ERROR CHECKING
        // response.ok is false if status code is 400-599 (client or server error)
        if (!response.ok) {
            // Parse the error message from the server's JSON response
            const error = await response.json();
            // Throw an error to jump to the catch block
            throw new Error(error.error || 'Something went wrong');
        }

        // SUCCESS: Parse and return the JSON response
        // This is what gets returned to the calling function
        return await response.json();

    } catch (error) {
        // ERROR HANDLING
        // This block runs if:
        // - Network request fails (no internet, server down)
        // - Server returns an error status code
        // - JSON parsing fails
        // - We explicitly threw an error above

        // Show error message to the user
        showError(error.message);

        // Re-throw the error so calling functions know something went wrong
        // This allows functions like createTodo() to handle errors their own way
        throw error;
    }
}

/**
 * LOAD ALL TODOS FROM SERVER
 *
 * PURPOSE: Fetches all todos from the backend database and displays them.
 * This is called when the page first loads and whenever we need to refresh the list.
 *
 * WHY ASYNC: We need to wait for the server to send us the todos before we can
 * display them. The 'await' keyword makes the code wait for the server's response.
 *
 * ERROR HANDLING: Uses try-catch-finally pattern:
 * - try: Attempt to load todos
 * - catch: Handle any errors that occur
 * - finally: Always runs, whether success or failure (perfect for hiding loading state)
 */
async function loadTodos() {
    // Show loading spinner while fetching data
    showLoading(true);

    try {
        // Make GET request to /api/todos endpoint
        // 'await' pauses execution until apiRequest completes
        const data = await apiRequest('/todos');

        // Update our local state with the todos from the server
        // Use || [] to default to empty array if data.todos is undefined
        todos = data.todos || [];

        // Display the todos on the page
        renderTodos();

        // Update the statistics (total, active, completed counts)
        updateStats();

    } catch (error) {
        // If loading fails, log the error to console for debugging
        // The error message is already shown to user by apiRequest()
        console.error('Failed to load todos:', error);

    } finally {
        // FINALLY BLOCK: Always executes, regardless of success or failure
        // This ensures we hide the loading state even if an error occurred
        showLoading(false);
    }
}

/**
 * CREATE A NEW TODO
 *
 * PURPOSE: Sends a new todo to the server to be saved in the database.
 *
 * WHY ASYNC: We must wait for the server to:
 * 1. Validate the todo data
 * 2. Save it to the database
 * 3. Return the saved todo with its new ID
 *
 * HOW API CALL WORKS:
 * - Method: POST (creating new resource)
 * - Endpoint: /api/todos
 * - Body: JSON string containing title and description
 * - Server responds with the newly created todo object (includes ID, timestamps)
 *
 * @param {string} title - The todo title
 * @param {string} description - The todo description (optional)
 * @returns {Promise} - Returns the newly created todo object
 */
async function createTodo(title, description) {
    try {
        // Make POST request to create new todo
        // JSON.stringify() converts JavaScript object to JSON string for transmission
        const newTodo = await apiRequest('/todos', {
            method: 'POST',  // POST method indicates we're creating a new resource
            body: JSON.stringify({ title, description }),  // Send todo data as JSON
        });

        // Add the new todo to the BEGINNING of our local array
        // unshift() adds to start, so newest todos appear first
        todos.unshift(newTodo);

        // Re-render the todo list to show the new todo
        renderTodos();

        // Update statistics to reflect the new todo
        updateStats();

        // Return the new todo in case the caller needs it
        return newTodo;

    } catch (error) {
        // Log error for debugging
        console.error('Failed to create todo:', error);

        // Re-throw so the calling function (handleAddTodo) knows creation failed
        throw error;
    }
}

/**
 * TOGGLE TODO COMPLETION STATUS
 *
 * PURPOSE: Marks a todo as completed or uncompleted.
 *
 * WHY ASYNC: We need to update the database on the server and wait for confirmation
 * before updating our local state. This ensures data consistency.
 *
 * HOW API CALL WORKS:
 * - Method: PATCH (partial update of existing resource)
 * - Endpoint: /api/todos/{id}/toggle
 * - Server toggles the completed status and returns updated todo
 *
 * @param {number} id - The ID of the todo to toggle
 */
async function toggleTodo(id) {
    try {
        // Make PATCH request to toggle completion status
        // PATCH is used for partial updates (only changing one field)
        const result = await apiRequest(`/todos/${id}/toggle`, {
            method: 'PATCH',
        });

        // Find the todo in our local array
        const todo = todos.find(t => t.id === id);

        if (todo) {
            // Update the local todo's completed status to match server
            todo.completed = result.completed;

            // Re-render to show visual changes (strikethrough, etc.)
            renderTodos();

            // Update statistics (active/completed counts changed)
            updateStats();
        }

    } catch (error) {
        // Log error - user already sees error message from apiRequest()
        console.error('Failed to toggle todo:', error);
    }
}

/**
 * DELETE A TODO
 *
 * PURPOSE: Permanently removes a todo from the database.
 *
 * WHY ASYNC: We must wait for the server to delete the todo from the database
 * before removing it from our local state. This prevents showing deleted todos
 * if the deletion fails.
 *
 * HOW API CALL WORKS:
 * - Method: DELETE (removing a resource)
 * - Endpoint: /api/todos/{id}
 * - Server deletes the todo and returns success confirmation
 *
 * @param {number} id - The ID of the todo to delete
 */
async function deleteTodo(id) {
    try {
        // Make DELETE request to remove todo from database
        await apiRequest(`/todos/${id}`, {
            method: 'DELETE',
        });

        // Remove the todo from our local array
        // filter() creates a new array excluding the deleted todo
        todos = todos.filter(t => t.id !== id);

        // Re-render the list without the deleted todo
        renderTodos();

        // Update statistics (total count decreased)
        updateStats();

    } catch (error) {
        // Log error for debugging
        console.error('Failed to delete todo:', error);
    }
}

// ============================================================================
// UI FUNCTIONS - USER INTERFACE INTERACTIONS
// ============================================================================
// These functions handle user interactions and update the visual display.
// They bridge the gap between user actions and API calls.

/**
 * HANDLE ADDING A NEW TODO
 *
 * PURPOSE: This function is called when the user clicks "Add Todo" or presses Enter.
 * It validates the input, calls the API to create the todo, and clears the form.
 *
 * VALIDATION: We check the input before sending to the server to provide
 * immediate feedback to the user and reduce unnecessary API calls.
 *
 * PROMISE HANDLING: Uses .then() and .catch() to handle the async createTodo result.
 * This is an alternative to async/await - both work, but .then() chains are useful
 * when you don't need to wait for the result before continuing.
 */
function handleAddTodo() {
    // Get input values and remove leading/trailing whitespace with trim()
    const title = todoTitleInput.value.trim();
    const description = todoDescriptionInput.value.trim();

    // VALIDATION: Check if title is empty
    if (!title) {
        showError('Please enter a todo title');
        todoTitleInput.focus();  // Put cursor back in input field
        return;  // Exit function early - don't create todo
    }

    // VALIDATION: Check if title is too long (database constraint)
    if (title.length > 200) {
        showError('Title must be 200 characters or less');
        return;  // Exit function early
    }

    // Call the async createTodo function
    // Use || null to send null instead of empty string for description
    createTodo(title, description || null)
        .then(() => {
            // SUCCESS: This runs after todo is successfully created
            // Clear the input fields
            todoTitleInput.value = '';
            todoDescriptionInput.value = '';
            // Focus back on title input for easy addition of next todo
            todoTitleInput.focus();
        })
        .catch(() => {
            // ERROR: This runs if createTodo fails
            // Error is already handled and displayed by createTodo function
            // We just need to catch it here to prevent unhandled promise rejection
        });
}

/**
 * RENDER TODOS TO THE PAGE
 *
 * PURPOSE: This function displays todos on the page based on the current filter.
 * It's called whenever the todo list changes (add, delete, toggle, filter change).
 *
 * HOW IT WORKS:
 * 1. Gets filtered todos based on current filter (all/active/completed)
 * 2. Shows empty state if no todos match the filter
 * 3. Generates HTML for each todo
 * 4. Attaches event listeners to interactive elements
 *
 * WHY RE-RENDER: Instead of manually updating individual elements, we regenerate
 * the entire list. This is simpler and ensures the UI always matches our data.
 */
function renderTodos() {
    // Get todos that match the current filter
    const filteredTodos = getFilteredTodos();

    // EMPTY STATE: Show message when no todos match the filter
    if (filteredTodos.length === 0) {
        todoList.style.display = 'none';      // Hide the todo list
        emptyState.style.display = 'block';   // Show "no todos" message
        return;  // Exit early - nothing to render
    }

    // Show todo list, hide empty state
    todoList.style.display = 'flex';
    emptyState.style.display = 'none';

    // GENERATE HTML: Create HTML for all todos and insert into DOM
    // map() transforms each todo object into HTML string
    // join('') combines all HTML strings into one
    todoList.innerHTML = filteredTodos.map(todo => createTodoElement(todo)).join('');

    // ATTACH EVENT LISTENERS: Add click handlers to dynamically created elements
    // We must do this after inserting HTML because the elements didn't exist before
    filteredTodos.forEach(todo => {
        // Find the todo element we just created
        const todoElement = document.querySelector(`[data-todo-id="${todo.id}"]`);

        if (todoElement) {
            // Find the checkbox and delete button within this todo
            const checkbox = todoElement.querySelector('.todo-checkbox');
            const deleteBtn = todoElement.querySelector('.btn-delete');

            // When checkbox is clicked, toggle the todo's completion status
            checkbox.addEventListener('click', () => toggleTodo(todo.id));

            // When delete button is clicked, confirm and then delete
            deleteBtn.addEventListener('click', () => {
                // Show confirmation dialog to prevent accidental deletion
                if (confirm('Are you sure you want to delete this todo?')) {
                    deleteTodo(todo.id);
                }
            });
        }
    });
}

/**
 * CREATE HTML FOR A SINGLE TODO
 *
 * PURPOSE: Generates the HTML markup for displaying one todo item.
 * This keeps our rendering logic organized and reusable.
 *
 * TEMPLATE LITERALS: Uses backticks (`) to create multi-line HTML strings.
 * ${} syntax allows embedding JavaScript expressions in the string.
 *
 * SECURITY: Uses escapeHtml() to prevent XSS (Cross-Site Scripting) attacks.
 * This ensures user input is displayed as text, not executed as code.
 *
 * @param {object} todo - The todo object to render
 * @returns {string} - HTML string for the todo item
 */
function createTodoElement(todo) {
    // Format the creation date in a readable format
    const createdDate = new Date(todo.created_at).toLocaleDateString('en-US', {
        month: 'short',  // "Jan", "Feb", etc.
        day: 'numeric',  // 1, 2, 3, etc.
        year: 'numeric'  // 2024, 2025, etc.
    });

    // Return HTML template literal
    // Ternary operators (? :) conditionally add CSS classes and content
    return `
        <div class="todo-item ${todo.completed ? 'completed' : ''}" data-todo-id="${todo.id}">
            <div class="todo-checkbox ${todo.completed ? 'checked' : ''}"></div>
            <div class="todo-content">
                <div class="todo-title">${escapeHtml(todo.title)}</div>
                ${todo.description ? `<div class="todo-description">${escapeHtml(todo.description)}</div>` : ''}
                <div class="todo-meta">
                    <span>📅 ${createdDate}</span>
                </div>
            </div>
            <div class="todo-actions">
                <button class="action-btn btn-delete">🗑️ Delete</button>
            </div>
        </div>
    `;
}

/**
 * GET FILTERED TODOS
 *
 * PURPOSE: Returns todos that match the current filter setting.
 * This allows users to view all, only active, or only completed todos.
 *
 * FILTER METHOD: Array.filter() creates a new array containing only items
 * that pass the test function. It doesn't modify the original array.
 *
 * @returns {array} - Array of todos matching the current filter
 */
function getFilteredTodos() {
    // Use switch statement to handle different filter cases
    switch (currentFilter) {
        case 'active':
            // Return only todos that are NOT completed
            return todos.filter(todo => !todo.completed);
        case 'completed':
            // Return only todos that ARE completed
            return todos.filter(todo => todo.completed);
        default:
            // 'all' filter: return all todos
            return todos;
    }
}

/**
 * UPDATE STATISTICS DISPLAY
 *
 * PURPOSE: Updates the counters showing total, active, and completed todos.
 * Called whenever the todo list changes.
 *
 * FILTER METHOD: We use filter() to count todos matching specific criteria.
 * The .length property gives us the count.
 */
function updateStats() {
    // Count total todos
    const total = todos.length;

    // Count active (not completed) todos
    const active = todos.filter(t => !t.completed).length;

    // Count completed todos
    const completed = todos.filter(t => t.completed).length;

    // Update the text content of the counter elements
    totalCount.textContent = total;
    activeCount.textContent = active;
    completedCount.textContent = completed;
}

/**
 * SHOW/HIDE LOADING STATE
 *
 * PURPOSE: Displays a loading indicator while fetching data from the server.
 * This provides visual feedback that something is happening.
 *
 * @param {boolean} show - true to show loading, false to hide
 */
function showLoading(show) {
    // Ternary operator: condition ? valueIfTrue : valueIfFalse
    loadingState.style.display = show ? 'block' : 'none';
    todoList.style.display = show ? 'none' : 'flex';
    emptyState.style.display = 'none';
}

/**
 * SHOW ERROR MESSAGE
 *
 * PURPOSE: Displays an error message to the user.
 * The message automatically disappears after 5 seconds.
 *
 * SETTIMEOUT: Schedules a function to run after a delay (in milliseconds).
 * 5000ms = 5 seconds. This provides a better user experience than permanent errors.
 *
 * @param {string} message - The error message to display
 */
function showError(message) {
    // Set the error message text
    errorText.textContent = message;

    // Show the error message container
    errorMessage.style.display = 'flex';

    // Automatically hide the error after 5 seconds
    setTimeout(() => {
        hideError();
    }, 5000);  // 5000 milliseconds = 5 seconds
}

/**
 * HIDE ERROR MESSAGE
 *
 * PURPOSE: Hides the error message from view.
 * Called automatically after 5 seconds, or can be called manually.
 */
function hideError() {
    errorMessage.style.display = 'none';
}

/**
 * ESCAPE HTML SPECIAL CHARACTERS
 *
 * PURPOSE: Prevents XSS (Cross-Site Scripting) attacks by converting HTML
 * special characters to their safe equivalents.
 *
 * SECURITY: If a user enters "<script>alert('hack')</script>" as a todo title,
 * this function ensures it's displayed as text, not executed as code.
 *
 * HOW IT WORKS: The browser automatically escapes text when setting textContent,
 * then we read it back as innerHTML to get the escaped version.
 *
 * Example: "<script>" becomes "<script>"
 *
 * @param {string} text - The text to escape
 * @returns {string} - HTML-safe text
 */
function escapeHtml(text) {
    // Create a temporary div element
    const div = document.createElement('div');

    // Set text content (browser automatically escapes special characters)
    div.textContent = text;

    // Return the escaped HTML
    return div.innerHTML;
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================
// Helper functions that provide useful functionality across the application.

/**
 * FORMAT DATE AS RELATIVE TIME
 *
 * PURPOSE: Converts a date string into human-readable relative time.
 * Examples: "Today", "Yesterday", "3 days ago", "Jan 15, 2024"
 *
 * NOTE: This function is defined but not currently used in the app.
 * It's kept here for potential future use.
 *
 * @param {string} dateString - ISO date string from the server
 * @returns {string} - Human-readable date string
 */
function formatDate(dateString) {
    // Parse the date string into a Date object
    const date = new Date(dateString);
    const now = new Date();

    // Calculate time difference in milliseconds
    const diffTime = Math.abs(now - date);

    // Convert milliseconds to days
    // 1000ms * 60s * 60min * 24hr = milliseconds in a day
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

    // Return appropriate string based on how long ago
    if (diffDays === 0) {
        return 'Today';
    } else if (diffDays === 1) {
        return 'Yesterday';
    } else if (diffDays < 7) {
        return `${diffDays} days ago`;
    } else {
        // For older dates, show the actual date
        return date.toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
            year: 'numeric'
        });
    }
}

// ============================================================================
// MODULE EXPORTS (FOR TESTING)
// ============================================================================
/**
 * PURPOSE: This section exports functions for testing purposes.
 *
 * WHY: When running tests (like with Jest or Mocha), we need to import
 * these functions into our test files. However, browsers don't support
 * Node.js module syntax (module.exports).
 *
 * THE CHECK: 'typeof module !== 'undefined'' checks if we're running in Node.js.
 * - In Node.js: module is defined, so we export the functions
 * - In browsers: module is undefined, so this code is skipped
 *
 * This allows the same file to work in both environments without errors.
 */
if (typeof module !== 'undefined' && module.exports) {
    // Export the main API functions for testing
    module.exports = {
        loadTodos,      // Test loading todos from API
        createTodo,     // Test creating new todos
        toggleTodo,     // Test toggling completion status
        deleteTodo,     // Test deleting todos
    };
}

// ============================================================================
// END OF FILE
// ============================================================================
// Made with Bob - Your AI coding assistant
//
// This file demonstrates literate programming principles:
// - Clear explanations of WHY code works, not just WHAT it does
// - Detailed comments on async/await and error handling patterns
// - Beginner-friendly explanations of JavaScript concepts
// - Security considerations (XSS prevention)
// - Best practices for API communication and state management
