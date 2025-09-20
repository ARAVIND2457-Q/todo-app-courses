import React, { useState, useEffect } from 'react';
import { getCourses, getEnrollments } from '../services/api';
import CourseCard from './CourseCard';

const CourseList = () => {
  const [courses, setCourses] = useState([]);
  const [enrollments, setEnrollments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [coursesResponse, enrollmentsResponse] = await Promise.all([
        getCourses(),
        getEnrollments()
      ]);
      setCourses(coursesResponse.data);
      setEnrollments(enrollmentsResponse.data);
    } catch (err) {
      setError('Failed to load courses');
      console.error('Error loading data:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleEnrollment = (course, enrollmentData) => {
    // Update enrollments state
    setEnrollments(prev => [...prev, enrollmentData.enrollment]);
  };

  const isEnrolled = (courseId) => {
    return enrollments.some(enrollment => enrollment.course_id === courseId);
  };

  if (loading) {
    return (
      <div className="course-list-container">
        <h2>Available Courses</h2>
        <div className="loading">Loading courses...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="course-list-container">
        <h2>Available Courses</h2>
        <div className="error">{error}</div>
      </div>
    );
  }

  return (
    <div className="course-list-container">
      <div className="course-header">
        <h2>Available Courses</h2>
        <div className="enrollment-summary">
          <p>You are enrolled in <strong>{enrollments.length}</strong> course{enrollments.length !== 1 ? 's' : ''}</p>
        </div>
      </div>

      {courses.length === 0 ? (
        <p className="no-courses">No courses available at the moment.</p>
      ) : (
        <div className="course-grid">
          {courses.map(course => (
            <CourseCard
              key={course.id}
              course={course}
              onEnroll={handleEnrollment}
            />
          ))}
        </div>
      )}

      {enrollments.length > 0 && (
        <div className="enrolled-courses">
          <h3>Your Enrolled Courses</h3>
          <div className="enrolled-list">
            {enrollments.map(enrollment => (
              <div key={enrollment.id} className="enrolled-item">
                <span className="enrolled-course-name">{enrollment.course_name}</span>
                <span className="enrolled-date">
                  Enrolled on {new Date(enrollment.enrolled_at).toLocaleDateString()}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default CourseList;
