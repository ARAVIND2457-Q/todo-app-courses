import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Todo API functions
export const getTodos = () => api.get('/todos');
export const createTodo = (todo) => api.post('/todos', todo);
export const updateTodo = (id, todo) => api.put(`/todos/${id}`, todo);
export const deleteTodo = (id) => api.delete(`/todos/${id}`);

// Course API functions
export const getCourses = () => api.get('/courses');

// Enrollment API functions
export const getEnrollments = () => api.get('/enrollments');
export const createEnrollment = (enrollment) => api.post('/enrollments', enrollment);
export const deleteEnrollment = (id) => api.delete(`/enrollments/${id}`);
export const enrollInCourse = (courseId) => api.post(`/courses/${courseId}/enroll`);

export default api;
