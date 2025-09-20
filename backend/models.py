from datetime import datetime

# Simple in-memory data store
todos_db = []
courses_db = []
enrollments_db = []
next_todo_id = 1
next_course_id = 1
next_enrollment_id = 1

class Todo:
    def __init__(self, title, description=None, completed=False, id=None):
        global next_todo_id
        self.id = id or next_todo_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.utcnow()
        if not id:
            next_todo_id += 1

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }

class Course:
    def __init__(self, name, description=None, instructor=None, duration=None, id=None):
        global next_course_id
        self.id = id or next_course_id
        self.name = name
        self.description = description
        self.instructor = instructor
        self.duration = duration
        if not id:
            next_course_id += 1

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'instructor': self.instructor,
            'duration': self.duration
        }

class Enrollment:
    def __init__(self, course_id, user_name="Student", id=None):
        global next_enrollment_id
        self.id = id or next_enrollment_id
        self.course_id = course_id
        self.user_name = user_name
        self.enrolled_at = datetime.utcnow()
        if not id:
            next_enrollment_id += 1

    def to_dict(self):
        course = next((c for c in courses_db if c.id == self.course_id), None)
        return {
            'id': self.id,
            'course_id': self.course_id,
            'course_name': course.name if course else 'Unknown Course',
            'user_name': self.user_name,
            'enrolled_at': self.enrolled_at.isoformat()
        }

# Initialize with sample data
def init_sample_data():
    global todos_db, courses_db, enrollments_db, next_todo_id, next_course_id, next_enrollment_id

    if not courses_db:
        courses_db = [
            Course(
                name="Introduction to Python",
                description="Learn the basics of Python programming language, including syntax, data types, and basic programming concepts.",
                instructor="Dr. Sarah Johnson",
                duration="6 weeks"
            ),
            Course(
                name="Web Development with React",
                description="Build modern web applications using React.js, including components, state management, and hooks.",
                instructor="Mike Chen",
                duration="8 weeks"
            ),
            Course(
                name="Database Design",
                description="Learn about relational databases, SQL, normalization, and best practices for database design.",
                instructor="Prof. David Wilson",
                duration="4 weeks"
            ),
            Course(
                name="Machine Learning Basics",
                description="Introduction to machine learning concepts, algorithms, and practical applications using Python.",
                instructor="Dr. Emily Rodriguez",
                duration="10 weeks"
            ),
            Course(
                name="Full Stack Development",
                description="Complete guide to building full-stack applications with modern technologies and best practices.",
                instructor="Alex Thompson",
                duration="12 weeks"
            )
        ]
        next_course_id = len(courses_db) + 1

    if not todos_db:
        todos_db = [
            Todo(
                title="Complete Python course",
                description="Finish all modules in the Introduction to Python course",
                completed=False
            ),
            Todo(
                title="Build a personal portfolio",
                description="Create a responsive portfolio website using React",
                completed=False
            ),
            Todo(
                title="Learn SQL queries",
                description="Practice advanced SQL queries and database operations",
                completed=True
            ),
            Todo(
                title="Set up development environment",
                description="Install and configure all necessary development tools",
                completed=True
            )
        ]
        next_todo_id = len(todos_db) + 1

    if not enrollments_db:
        enrollments_db = [
            Enrollment(course_id=1, user_name="Student"),
            Enrollment(course_id=2, user_name="Student")
        ]
        next_enrollment_id = len(enrollments_db) + 1

# Initialize sample data
init_sample_data()
