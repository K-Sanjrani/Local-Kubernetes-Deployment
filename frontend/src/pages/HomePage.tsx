import React from 'react';
import { Link } from 'react-router-dom';

const HomePage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <nav className="flex items-center justify-between p-6">
        <div className="flex items-center">
          <div className="bg-indigo-600 w-10 h-10 rounded-lg flex items-center justify-center">
            <span className="text-white font-bold text-xl">T</span>
          </div>
          <span className="ml-3 text-xl font-semibold text-gray-800">TaskMaster</span>
        </div>
        <div className="hidden md:flex space-x-8">
          <Link to="/" className="text-gray-600 hover:text-indigo-600 font-medium">Home</Link>
          <Link to="/features" className="text-gray-600 hover:text-indigo-600 font-medium">Features</Link>
          <Link to="/about" className="text-gray-600 hover:text-indigo-600 font-medium">About</Link>
          <Link to="/technical-overview" className="text-gray-600 hover:text-indigo-600 font-medium">Tech Overview</Link>
        </div>
        <div className="flex space-x-4">
          <Link to="/login" className="px-4 py-2 text-indigo-600 font-medium hover:text-indigo-800 transition-colors">Sign In</Link>
          <Link to="/signup" className="px-4 py-2 bg-indigo-600 text-white font-medium rounded-lg hover:bg-indigo-700 transition-colors">Get Started</Link>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-20 pb-16">
        <div className="text-center">
          <h1 className="text-5xl md:text-6xl font-extrabold text-gray-900 mb-6 leading-tight">
            Take Control of Your <span className="text-indigo-600">Tasks</span>
          </h1>
          <p className="mt-6 max-w-2xl mx-auto text-xl text-gray-600 mb-10">
            A beautifully designed todo application to help you stay organized, boost productivity, and achieve your goals.
          </p>
          <div className="flex flex-col sm:flex-row justify-center gap-4">
            <Link to="/signup" className="px-8 py-4 bg-gradient-to-r from-indigo-600 to-purple-600 text-white font-bold rounded-xl shadow-lg hover:shadow-xl transform hover:-translate-y-1 transition-all duration-300 text-lg">
              Get Started - It's Free
            </Link>
            <Link to="/demo" className="px-8 py-4 bg-white text-indigo-600 font-bold rounded-xl shadow-lg hover:shadow-xl border border-indigo-100 transform hover:-translate-y-1 transition-all duration-300 text-lg">
              View Demo
            </Link>
          </div>
        </div>

        <div className="mt-16 max-w-5xl mx-auto">
          <div className="bg-gradient-to-br from-purple-50 to-indigo-100 rounded-2xl shadow-xl p-6 border border-gray-100">
            <h2 className="text-2xl font-bold text-center text-gray-800 mb-6">Try Our AI Assistant</h2>
            <div className="bg-white rounded-xl shadow-lg p-4">
              <div className="h-64 overflow-y-auto mb-4 bg-gray-50 rounded-lg p-4">
                <div className="mb-3">
                  <div className="bg-indigo-100 text-indigo-800 rounded-lg p-3 max-w-[80%] inline-block">
                    <p className="font-semibold">AI Assistant:</p>
                    <p>Hello! I'm your AI task assistant. How can I help you manage your tasks today?</p>
                  </div>
                </div>
                <div className="mb-3 text-right">
                  <div className="bg-purple-100 text-purple-800 rounded-lg p-3 max-w-[80%] inline-block ml-auto">
                    <p className="font-semibold">You:</p>
                    <p>Add a task to buy groceries</p>
                  </div>
                </div>
                <div className="mb-3">
                  <div className="bg-indigo-100 text-indigo-800 rounded-lg p-3 max-w-[80%] inline-block">
                    <p className="font-semibold">AI Assistant:</p>
                    <p>I've added 'buy groceries' to your task list. Is there anything else I can help you with?</p>
                  </div>
                </div>
              </div>
              <div className="flex gap-2">
                <input
                  type="text"
                  placeholder="Ask the AI assistant to manage your tasks..."
                  className="flex-1 p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-500"
                  disabled
                />
                <button
                  className="bg-gradient-to-r from-purple-500 to-indigo-500 text-white px-6 py-3 rounded-lg font-semibold hover:from-purple-600 hover:to-indigo-600 transition-all duration-300"
                  disabled
                >
                  Send
                </button>
              </div>
              <p className="text-center text-sm text-gray-500 mt-3">This is a demo. Sign up to use the full AI assistant.</p>
            </div>
          </div>
        </div>

      </main>

      <footer className="bg-white border-t border-gray-200 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="md:flex md:items-center md:justify-between">
            <div className="flex items-center">
              <div className="bg-indigo-600 w-8 h-8 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold">T</span>
              </div>
              <span className="ml-2 text-lg font-semibold text-gray-800">TaskMaster</span>
            </div>
            <div className="mt-8 md:mt-0 flex space-x-6">
              <Link to="/privacy" className="text-gray-500 hover:text-gray-700">Privacy Policy</Link>
              <Link to="/terms" className="text-gray-500 hover:text-gray-700">Terms of Service</Link>
              <Link to="/contact" className="text-gray-500 hover:text-gray-700">Contact</Link>
            </div>
          </div>
          <div className="mt-8 text-center text-gray-500 text-sm">
            © {new Date().getFullYear()} TaskMaster. All rights reserved.
          </div>
        </div>
      </footer>
    </div>
  );
};

export default HomePage;