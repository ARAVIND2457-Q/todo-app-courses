# Todo App with Flask and React

A full-stack todo application built with Flask backend and React frontend, featuring course listings and modern UI design.

## Features

- ✅ Create, read, update, and delete todos
- ✅ Mark todos as complete/incomplete
- ✅ Edit todos inline
- ✅ View available courses
- ✅ Responsive design
- ✅ Modern UI with clean styling
- ✅ RESTful API backend

## Tech Stack

### Backend
- **Flask** - Python web framework
- **SQLAlchemy** - Database ORM
- **SQLite** - Database
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **React** - UI library
- **Vite** - Build tool and dev server
- **Modern CSS** - Styling with responsive design

## Project Structure

```
├── backend/                 # Flask backend
│   ├── app.py              # Main Flask application
│   ├── models.py           # Database models
│   ├── routes.py           # API endpoints
│   ├── config.py           # Configuration
│   ├── requirements.txt    # Python dependencies
│   └── init_db.py          # Database initialization
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── App.jsx         # Main app component
│   │   └── App.css         # Styling
│   ├── package.json        # Node dependencies
│   └── vite.config.js      # Vite configuration
└── README.md              # This file
```

## Setup Instructions

### 1. Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Initialize the database with sample data:
   ```bash
   python init_db.py
   ```

4. Start the Flask development server:
   ```bash
   python app.py
   ```

The backend will run on `http://localhost:5000`

### 2. Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the Vite development server:
   ```bash
   npm run dev
   ```

The frontend will run on `http://localhost:3000`

## API Endpoints

### Todos
- `GET /api/todos` - Get all todos
- `POST /api/todos` - Create a new todo
- `GET /api/todos/<id>` - Get a specific todo
- `PUT /api/todos/<id>` - Update a todo
- `DELETE /api/todos/<id>` - Delete a todo

### Courses
- `GET /api/courses` - Get all courses

## Usage

1. Open your browser and go to `http://localhost:3000`
2. You'll see the todo app with sample todos and courses
3. Add new todos using the form
4. Edit existing todos by clicking the "Edit" button
5. Mark todos as complete by checking the checkbox
6. Delete todos using the "Delete" button
7. Browse available courses in the right column

## Development

- Backend runs on port 5000
- Frontend runs on port 3000
- The frontend is configured to proxy API requests to the backend
- Database is SQLite and will be created automatically

## Sample Data

The application comes with sample data including:
- 5 sample courses (Python, React, Database Design, ML, Full Stack)
- 4 sample todos with different completion states

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request
