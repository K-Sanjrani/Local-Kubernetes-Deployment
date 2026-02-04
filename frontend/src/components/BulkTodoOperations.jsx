// frontend/src/components/BulkTodoOperations.jsx
import React from 'react';

const BulkTodoOperations = ({ 
  selectedTodos, 
  setSelectedTodos, 
  todos, 
  handleBulkDelete, 
  handleBulkToggleComplete 
}) => {
  const handleSelectAll = (e) => {
    if (e.target.checked) {
      setSelectedTodos(todos.map(todo => todo.id));
    } else {
      setSelectedTodos([]);
    }
  };

  const handleTodoSelection = (todoId) => {
    if (selectedTodos.includes(todoId)) {
      setSelectedTodos(selectedTodos.filter(id => id !== todoId));
    } else {
      setSelectedTodos([...selectedTodos, todoId]);
    }
  };

  const areAllSelected = todos.length > 0 && todos.length === selectedTodos.length;

  return (
    <div className="bg-white shadow overflow-hidden sm:rounded-md mb-4">
      <div className="p-4 border-b border-gray-200">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <input
              id="select-all"
              type="checkbox"
              checked={areAllSelected}
              onChange={handleSelectAll}
              className="h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
            />
            <label htmlFor="select-all" className="ml-2 block text-sm text-gray-900">
              Select all ({selectedTodos.length} of {todos.length} selected)
            </label>
          </div>
          
          <div className="flex space-x-2">
            <button
              onClick={() => handleBulkToggleComplete(selectedTodos)}
              disabled={selectedTodos.length === 0}
              className="inline-flex items-center px-3 py-1 border border-transparent text-sm leading-4 font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50"
            >
              Toggle Complete
            </button>
            <button
              onClick={() => handleBulkDelete(selectedTodos)}
              disabled={selectedTodos.length === 0}
              className="inline-flex items-center px-3 py-1 border border-transparent text-sm leading-4 font-medium rounded-md text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50"
            >
              Delete Selected
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default BulkTodoOperations;