import React, { useState } from 'react';
import { enrollInCourse } from '../services/api';

const CourseCard = ({ course, onEnroll }) => {
  const [isEnrolling, setIsEnrolling] = useState(false);
  const [isEnrolled, setIsEnrolled] = useState(false);

  const handleEnroll = async () => {
    setIsEnrolling(true);
    try {
      const response = await enrollInCourse(course.id);
      setIsEnrolled(true);
      if (onEnroll) {
        onEnroll(course, response.data);
      }
      alert(`Successfully enrolled in ${course.name}!`);
    } catch (error) {
      console.error('Enrollment error:', error);
      if (error.response?.data?.error) {
        alert(error.response.data.error);
      } else {
        alert('Failed to enroll in course. Please try again.');
      }
    } finally {
      setIsEnrolling(false);
    }
  };

  return (
    <div className="course-card">
      <div className="course-header">
        <h3 className="course-title">{course.name}</h3>
        <div className="course-duration">{course.duration}</div>
      </div>

      <div className="course-body">
        <p className="course-description">{course.description}</p>
        <div className="course-instructor">
          <strong>Instructor:</strong> {course.instructor}
        </div>
      </div>

      <div className="course-footer">
        <button
          className={`enroll-button ${isEnrolled ? 'enrolled' : ''}`}
          onClick={handleEnroll}
          disabled={isEnrolling || isEnrolled}
        >
          {isEnrolling ? 'Enrolling...' : isEnrolled ? '✓ Enrolled' : 'Enroll Now'}
        </button>
      </div>
    </div>
  );
};

export default CourseCard;
