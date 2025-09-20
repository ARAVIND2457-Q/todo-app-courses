  import React, { useState, useEffect } from 'react';
import TodoList from './components/TodoList';
import AddTodo from './components/AddTodo';
import CourseList from './components/CourseList';
import { getTodos, createTodo, updateTodo, deleteTodo } from './services/api';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('todos');
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);

  // Load todos on component mount
  useEffect(() => {
    loadTodos();
  }, []);

  const loadTodos = async () => {
    try {
      setLoading(true);
      const response = await getTodos();
      setTodos(response.data);
    } catch (error) {
      console.error('Error loading todos:', error);
      // Fallback to empty array if API fails
      setTodos([]);
    } finally {
      setLoading(false);
    }
  };

  const handleAddTodo = async (todoData) => {
    try {
      const response = await createTodo(todoData);
      setTodos([...todos, response.data]);
    } catch (error) {
      console.error('Error adding todo:', error);
    }
  };

  const handleUpdateTodo = async (id, updates) => {
    try {
      const response = await updateTodo(id, updates);
      setTodos(todos.map(todo =>
        todo.id === id ? response.data : todo
      ));
    } catch (error) {
      console.error('Error updating todo:', error);
    }
  };

  const handleDeleteTodo = async (id) => {
    try {
      await deleteTodo(id);
      setTodos(todos.filter(todo => todo.id !== id));
    } catch (error) {
      console.error('Error deleting todo:', error);
    }
  };

  const handleToggleTodo = async (id) => {
    const todo = todos.find(t => t.id === id);
    if (todo) {
      await handleUpdateTodo(id, { completed: !todo.completed });
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>📚 Course Management System</h1>
        <p>Manage your todos and enroll in courses</p>
      </header>

      <nav className="app-nav">
        <button
          className={`nav-button ${activeTab === 'todos' ? 'active' : ''}`}
          onClick={() => setActiveTab('todos')}
        >
          📝 Todos
        </button>
        <button
          className={`nav-button ${activeTab === 'courses' ? 'active' : ''}`}
          onClick={() => setActiveTab('courses')}
        >
          🎓 Courses
        </button>
      </nav>

      <main className="app-main">
        {activeTab === 'todos' && (
          <div className="todos-section">
            <AddTodo onAdd={handleAddTodo} />
            {loading ? (
              <p>Loading todos...</p>
            ) : (
              <TodoList
                todos={todos}
                onUpdate={handleUpdateTodo}
                onDelete={handleDeleteTodo}
                onToggle={handleToggleTodo}
              />
            )}
          </div>
        )}
        {activeTab === 'courses' && <CourseList />}
      </main>

      <footer className="app-footer">
        <p>Built with React & Flask | Course Management System</p>
      </footer>
    </div>
  );
}

export default App;
