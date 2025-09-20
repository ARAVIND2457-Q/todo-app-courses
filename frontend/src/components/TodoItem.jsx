import { useState } from 'react'

function TodoItem({ todo, onUpdate, onDelete }) {
  const [isEditing, setIsEditing] = useState(false)
  const [editTitle, setEditTitle] = useState(todo.title)
  const [editDescription, setEditDescription] = useState(todo.description || '')

  const handleToggle = () => {
    onUpdate(todo.id, { completed: !todo.completed })
  }

  const handleSave = () => {
    onUpdate(todo.id, {
      title: editTitle,
      description: editDescription
    })
    setIsEditing(false)
  }

  const handleCancel = () => {
    setEditTitle(todo.title)
    setEditDescription(todo.description || '')
    setIsEditing(false)
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSave()
    } else if (e.key === 'Escape') {
      handleCancel()
    }
  }

  return (
    <div className={`todo-item ${todo.completed ? 'completed' : ''}`}>
      <div className="todo-content">
        {isEditing ? (
          <div className="edit-form">
            <input
              type="text"
              value={editTitle}
              onChange={(e) => setEditTitle(e.target.value)}
              onKeyDown={handleKeyPress}
              className="edit-title"
              placeholder="Todo title"
            />
            <textarea
              value={editDescription}
              onChange={(e) => setEditDescription(e.target.value)}
              onKeyDown={handleKeyPress}
              className="edit-description"
              placeholder="Description (optional)"
              rows="2"
            />
            <div className="edit-actions">
              <button onClick={handleSave} className="save-btn">Save</button>
              <button onClick={handleCancel} className="cancel-btn">Cancel</button>
            </div>
          </div>
        ) : (
          <>
            <div className="todo-header">
              <input
                type="checkbox"
                checked={todo.completed}
                onChange={handleToggle}
                className="todo-checkbox"
              />
              <h3 className="todo-title">{todo.title}</h3>
            </div>
            {todo.description && (
              <p className="todo-description">{todo.description}</p>
            )}
            <div className="todo-meta">
              <span className="todo-date">
                Created: {new Date(todo.created_at).toLocaleDateString()}
              </span>
            </div>
          </>
        )}
      </div>

      {!isEditing && (
        <div className="todo-actions">
          <button
            onClick={() => setIsEditing(true)}
            className="edit-btn"
            title="Edit todo"
          >
            Edit
          </button>
          <button
            onClick={() => onDelete(todo.id)}
            className="delete-btn"
            title="Delete todo"
          >
            Delete
          </button>
        </div>
      )}
    </div>
  )
}

export default TodoItem
