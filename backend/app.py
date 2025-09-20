from flask import Flask
from flask_cors import CORS
from config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
CORS(app)

# Import and register routes
from routes import api_bp
app.register_blueprint(api_bp, url_prefix='/api')

if __name__ == '__main__':
    print("🚀 Starting Course Management System Backend...")
    print("📍 Backend will be available at: http://localhost:5000")
    print("📍 API endpoints:")
    print("   GET  /api/todos           - Get all todos")
    print("   POST /api/todos          - Create new todo")
    print("   GET  /api/todos/:id       - Get specific todo")
    print("   PUT  /api/todos/:id       - Update todo")
    print("   DELETE /api/todos/:id     - Delete todo")
    print("   GET  /api/courses        - Get all courses")
    print("   POST /api/courses/:id/enroll - Enroll in course")
    print("   GET  /api/enrollments    - Get all enrollments")
    print("   POST /api/enrollments    - Create enrollment")
    print("   DELETE /api/enrollments/:id - Cancel enrollment")
    app.run(debug=True, host='0.0.0.0', port=5000)
