import TodoItem from './TodoItem'

function TodoList({ todos, onUpdate, onDelete }) {
  if (todos.length === 0) {
    return <p className="empty-message">No todos yet. Add one above!</p>
  }

  return (
    <div className="todo-list">
      {todos.map(todo => (
        <TodoItem
          key={todo.id}
          todo={todo}
          onUpdate={onUpdate}
          onDelete={onDelete}
        />
      ))}
    </div>
  )
}

export default TodoList
