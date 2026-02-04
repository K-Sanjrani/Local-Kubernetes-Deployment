import React, { useState, useEffect } from 'react';
import ChatInterface from '../components/ChatInterface';
import { useNavigate } from 'react-router-dom';

const ChatPage = () => {
  const [user, setUser] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    // Check if user is authenticated
    const token = localStorage.getItem('token');
    const userData = localStorage.getItem('user');

    if (!token || !userData) {
      // If not authenticated, redirect to login
      navigate('/login');
      return;
    }

    try {
      const parsedUser = JSON.parse(userData);
      setUser(parsedUser);
    } catch (error) {
      console.error('Error parsing user data:', error);
      navigate('/login');
    }
  }, [navigate]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-indigo-100">
      <header className="bg-gradient-to-r from-purple-600 to-indigo-600 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center">
            <h1 className="text-3xl font-bold text-white">Todo Chat Assistant</h1>
            {user && (
              <div className="text-white">
                Welcome, <span className="font-semibold">{user.name || user.email}</span>
              </div>
            )}
          </div>
          <p className="mt-2 text-purple-200">
            Chat with our AI assistant to manage your tasks with natural language
          </p>
        </div>
      </header>
      <main className="max-w-4xl mx-auto py-8 px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-2xl shadow-xl p-6">
          <div className="mb-6">
            <h2 className="text-xl font-semibold text-gray-800 mb-2">How to use the Todo Assistant</h2>
            <ul className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm text-gray-600">
              <li className="bg-purple-50 p-3 rounded-lg"><span className="font-medium">Add tasks:</span> "Add a task to buy groceries"</li>
              <li className="bg-indigo-50 p-3 rounded-lg"><span className="font-medium">View tasks:</span> "Show me my tasks"</li>
              <li className="bg-blue-50 p-3 rounded-lg"><span className="font-medium">Complete tasks:</span> "Mark task 1 as complete"</li>
            </ul>
          </div>
          <ChatInterface />
        </div>
      </main>
    </div>
  );
};

export default ChatPage;