from flask import Blueprint, request, jsonify
from models import todos_db, courses_db, enrollments_db, Todo, Course, Enrollment

api_bp = Blueprint('api', __name__)

# Todo routes
@api_bp.route('/todos', methods=['GET'])
def get_todos():
    return jsonify([todo.to_dict() for todo in todos_db])

@api_bp.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400

    todo = Todo(
        title=data['title'],
        description=data.get('description', ''),
        completed=data.get('completed', False)
    )
    todos_db.append(todo)
    return jsonify(todo.to_dict()), 201

@api_bp.route('/todos/<int:id>', methods=['GET'])
def get_todo(id):
    todo = next((t for t in todos_db if t.id == id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    return jsonify(todo.to_dict())

@api_bp.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):
    todo = next((t for t in todos_db if t.id == id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404

    data = request.get_json()

    if 'title' in data:
        todo.title = data['title']
    if 'description' in data:
        todo.description = data['description']
    if 'completed' in data:
        todo.completed = data['completed']

    return jsonify(todo.to_dict())

@api_bp.route('/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):
    global todos_db
    todo = next((t for t in todos_db if t.id == id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404

    todos_db = [t for t in todos_db if t.id != id]
    return jsonify({'message': 'Todo deleted'})

# Course routes
@api_bp.route('/courses', methods=['GET'])
def get_courses():
    return jsonify([course.to_dict() for course in courses_db])

# Enrollment routes
@api_bp.route('/enrollments', methods=['GET'])
def get_enrollments():
    return jsonify([enrollment.to_dict() for enrollment in enrollments_db])

@api_bp.route('/enrollments', methods=['POST'])
def create_enrollment():
    data = request.get_json()
    if not data or not data.get('course_id'):
        return jsonify({'error': 'Course ID is required'}), 400

    course_id = data['course_id']
    user_name = data.get('user_name', 'Student')

    # Check if course exists
    course = next((c for c in courses_db if c.id == course_id), None)
    if not course:
        return jsonify({'error': 'Course not found'}), 404

    # Check if already enrolled
    existing_enrollment = next((e for e in enrollments_db
                               if e.course_id == course_id and e.user_name == user_name), None)
    if existing_enrollment:
        return jsonify({'error': 'Already enrolled in this course'}), 400

    enrollment = Enrollment(course_id=course_id, user_name=user_name)
    enrollments_db.append(enrollment)
    return jsonify(enrollment.to_dict()), 201

@api_bp.route('/enrollments/<int:id>', methods=['DELETE'])
def delete_enrollment(id):
    global enrollments_db
    enrollment = next((e for e in enrollments_db if e.id == id), None)
    if not enrollment:
        return jsonify({'error': 'Enrollment not found'}), 404

    enrollments_db = [e for e in enrollments_db if e.id != id]
    return jsonify({'message': 'Enrollment cancelled'})

@api_bp.route('/courses/<int:id>/enroll', methods=['POST'])
def enroll_in_course(id):
    """Quick enroll endpoint for a specific course"""
    course = next((c for c in courses_db if c.id == id), None)
    if not course:
        return jsonify({'error': 'Course not found'}), 404

    # Check if already enrolled
    existing_enrollment = next((e for e in enrollments_db
                               if e.course_id == id and e.user_name == 'Student'), None)
    if existing_enrollment:
        return jsonify({'error': 'Already enrolled in this course'}), 400

    enrollment = Enrollment(course_id=id, user_name='Student')
    enrollments_db.append(enrollment)
    return jsonify({
        'message': f'Successfully enrolled in {course.name}!',
        'enrollment': enrollment.to_dict()
    }), 201
