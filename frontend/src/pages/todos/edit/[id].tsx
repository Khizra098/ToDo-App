import React, { useEffect } from 'react';
import { useRouter } from 'next/router';
import TodoForm from '../../../components/TodoForm';
import { useAuth } from '../../../hooks/useAuth';

// This is a placeholder implementation - in a real app, you would fetch the specific todo
// and pass it to the TodoForm component
const EditTodoPage: React.FC = () => {
  const router = useRouter();
  const { id } = router.query;
  const { isAuthenticated } = useAuth();

  useEffect(() => {
    if (!isAuthenticated) {
      router.push('/auth/signin');
    }
  }, [isAuthenticated, router]);

  if (!isAuthenticated) {
    return null;
  }

  // In a real implementation, you would fetch the todo with the given ID
  // For now, we'll use a placeholder todo
  const placeholderTodo = {
    id: parseInt(id as string, 10),
    title: 'Sample Todo Title',
    description: 'Sample description for the todo',
    completed: false
  };

  const handleFormSubmit = () => {
    router.push('/todos');
  };

  const handleFormCancel = () => {
    router.push('/todos');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex">
              <div className="flex-shrink-0 flex items-center">
                <h1 className="text-xl font-bold text-gray-900">Todo App</h1>
              </div>
            </div>
          </div>
        </div>
      </nav>

      <main>
        <div className="max-w-3xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="card p-6">
              <div className="mb-6">
                <h3 className="text-lg leading-6 font-medium text-gray-900">
                  Edit Todo
                </h3>
              </div>
              <TodoForm
                initialTodo={placeholderTodo}
                onSubmit={handleFormSubmit}
                onCancel={handleFormCancel}
              />
            </div>
          </div>
        </div>
      </main>
    </div>
  );
};

export default EditTodoPage;