# Todo App - Frontend

A modern, responsive frontend for the Todo application built with vanilla JavaScript, HTML5, and CSS3.

## Features

- ✅ Clean and modern UI design
- ✅ Fully responsive (mobile, tablet, desktop)
- ✅ Real-time statistics (Total, Active, Completed)
- ✅ Filter todos by status (All, Active, Completed)
- ✅ Add todos with title and optional description
- ✅ Toggle todo completion status
- ✅ Delete todos with confirmation
- ✅ Error handling and user feedback
- ✅ Loading states
- ✅ Smooth animations and transitions
- ✅ Dark mode support (based on system preference)
- ✅ Accessibility features

## Prerequisites

- A modern web browser (Chrome, Firefox, Safari, Edge)
- Backend API running on `http://localhost:5000`

## Installation

No installation required! The frontend uses vanilla JavaScript with no build process or dependencies.

## Running the Application

### Option 1: Open Directly in Browser

Simply open `index.html` in your web browser:

```bash
# On macOS
open index.html

# On Linux
xdg-open index.html

# On Windows
start index.html
```

### Option 2: Use a Local Server (Recommended)

For better CORS handling and a more production-like environment:

**Using Python:**
```bash
# Python 3
python3 -m http.server 8000

# Then open http://localhost:8000 in your browser
```

**Using Node.js (with http-server):**
```bash
npx http-server -p 8000

# Then open http://localhost:8000 in your browser
```

**Using VS Code Live Server:**
1. Install the "Live Server" extension
2. Right-click on `index.html`
3. Select "Open with Live Server"

## Usage

### Adding a Todo

1. Enter a title in the "What needs to be done?" field (required)
2. Optionally add a description in the text area below
3. Click the "Add Todo" button or press Enter
4. The todo will appear at the top of the list

### Completing a Todo

- Click the checkbox next to any todo to mark it as complete
- Click again to mark it as incomplete
- Completed todos will have a strikethrough style

### Deleting a Todo

1. Click the "🗑️ Delete" button on any todo
2. Confirm the deletion in the popup dialog
3. The todo will be removed from the list

### Filtering Todos

Use the filter buttons to view:
- **All**: Show all todos
- **Active**: Show only incomplete todos
- **Completed**: Show only completed todos

### Statistics

The stats section shows:
- **Total**: Total number of todos
- **Active**: Number of incomplete todos
- **Completed**: Number of completed todos

## Project Structure

```
frontend/
├── index.html      # Main HTML structure
├── styles.css      # All styling and responsive design
├── app.js          # JavaScript for API interactions and UI logic
└── README.md       # This file
```

## API Configuration

The frontend connects to the backend API at `http://localhost:5000/api`. To change this:

1. Open `app.js`
2. Modify the `API_BASE_URL` constant at the top of the file:
   ```javascript
   const API_BASE_URL = 'http://your-api-url:port/api';
   ```

## Browser Compatibility

The application works on all modern browsers:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Features in Detail

### Responsive Design

The application adapts to different screen sizes:
- **Desktop** (>768px): Full layout with side-by-side elements
- **Tablet** (768px): Adjusted spacing and layout
- **Mobile** (<480px): Stacked layout optimized for touch

### Accessibility

- Semantic HTML structure
- Keyboard navigation support
- ARIA labels where appropriate
- High contrast colors
- Focus indicators
- Reduced motion support for users with motion sensitivity

### Error Handling

The app provides user-friendly error messages for:
- Network errors
- API failures
- Validation errors
- Empty input fields

### Performance

- Minimal DOM manipulation
- Efficient event delegation
- No external dependencies
- Fast load times
- Smooth animations with CSS transforms

## Customization

### Colors

Edit the CSS variables in `styles.css`:

```css
:root {
    --primary-color: #6366f1;      /* Main brand color */
    --success-color: #10b981;      /* Success/complete color */
    --danger-color: #ef4444;       /* Delete/error color */
    /* ... more variables */
}
```

### Animations

Adjust animation speeds in `styles.css`:

```css
:root {
    --transition: all 0.3s ease;   /* Global transition speed */
}
```

### Layout

Modify the container max-width in `styles.css`:

```css
.container {
    max-width: 800px;  /* Change this value */
}
```

## Troubleshooting

### CORS Errors

If you see CORS errors in the browser console:
1. Make sure the backend is running
2. Verify CORS is enabled in the backend (`Flask-CORS`)
3. Use a local server instead of opening the file directly

### Todos Not Loading

1. Check that the backend is running on `http://localhost:5000`
2. Open browser DevTools (F12) and check the Console for errors
3. Verify the API_BASE_URL in `app.js` is correct
4. Test the backend API directly with curl

### Styling Issues

1. Clear your browser cache (Ctrl+Shift+R or Cmd+Shift+R)
2. Check that `styles.css` is in the same directory as `index.html`
3. Verify there are no console errors

## Development

### Making Changes

1. Edit the files directly
2. Refresh the browser to see changes
3. No build process required!

### Testing

Open the browser DevTools Console to:
- View API requests and responses
- Check for JavaScript errors
- Monitor network activity
- Debug issues

### Code Structure

**app.js** is organized into sections:
- API Configuration
- State Management
- DOM Elements
- Event Listeners
- API Functions
- UI Functions
- Utility Functions

## Future Enhancements

Potential features to add:
- [ ] Edit todo functionality
- [ ] Due dates for todos
- [ ] Priority levels
- [ ] Categories/tags
- [ ] Search functionality
- [ ] Bulk actions (complete all, delete completed)
- [ ] Local storage backup
- [ ] Drag and drop reordering
- [ ] Export/import todos

## License

This project is open source and available for educational purposes.

## Credits

Made with ❤️ by Bob