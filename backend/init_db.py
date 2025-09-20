from app import app, db
from models import Todo, Course

def init_database():
    """Initialize the database with sample data"""
    with app.app_context():
        # Create all tables
        db.create_all()

        # Sample courses
        courses = [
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

        # Sample todos
        todos = [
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

        # Add sample data if tables are empty
        if Course.query.count() == 0:
            for course in courses:
                db.session.add(course)
            print("Added sample courses to database")

        if Todo.query.count() == 0:
            for todo in todos:
                db.session.add(todo)
            print("Added sample todos to database")

        db.session.commit()
        print("Database initialized successfully!")

if __name__ == '__main__':
    init_database()
