import React from 'react';
import { useRouter } from 'next/router';
import TodoForm from '../../components/TodoForm';
import { useAuth } from '../../hooks/useAuth';

const CreateTodoPage: React.FC = () => {
  const router = useRouter();
  const { isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    router.push('/auth/signin');
    return null;
  }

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
                  Create New Todo
                </h3>
              </div>
              <TodoForm
                onSubmit={() => router.push('/todos')}
                onCancel={() => router.push('/todos')}
              />
            </div>
          </div>
        </div>
      </main>
    </div>
  );
};

export default CreateTodoPage;