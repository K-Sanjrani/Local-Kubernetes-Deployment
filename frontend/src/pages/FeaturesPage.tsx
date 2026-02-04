import React from 'react';
import { Link } from 'react-router-dom';

const FeaturesPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-4">
            Powerful <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-indigo-600">Features</span>
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Discover the innovative capabilities that make our Todo Chatbot stand out
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-16">
          <div className="card p-6 text-center">
            <div className="text-4xl mb-4">🤖</div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">AI-Powered Assistance</h3>
            <p className="text-gray-600">
              Our advanced AI understands natural language, context, and intent to manage your tasks intelligently.
            </p>
          </div>

          <div className="card p-6 text-center">
            <div className="text-4xl mb-4">💬</div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">Conversational Interface</h3>
            <p className="text-gray-600">
              Simply talk to your assistant in plain English. No complex commands or syntax to remember.
            </p>
          </div>

          <div className="card p-6 text-center">
            <div className="text-4xl mb-4">⚡</div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">Instant Productivity</h3>
            <p className="text-gray-600">
              Add, update, and manage tasks faster than traditional methods with our streamlined interface.
            </p>
          </div>

          <div className="card p-6 text-center">
            <div className="text-4xl mb-4">🔒</div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">Secure & Private</h3>
            <p className="text-gray-600">
              Your data is encrypted and stored securely. We prioritize your privacy and data protection.
            </p>
          </div>

          <div className="card p-6 text-center">
            <div className="text-4xl mb-4">🔄</div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">Sync Across Devices</h3>
            <p className="text-gray-600">
              Access your tasks from anywhere. Seamless synchronization across all your devices.
            </p>
          </div>

          <div className="card p-6 text-center">
            <div className="text-4xl mb-4">🔔</div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">Smart Reminders</h3>
            <p className="text-gray-600">
              Intelligent notifications that adapt to your schedule and priorities to keep you on track.
            </p>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-3xl font-bold text-center text-gray-800 mb-8">Advanced Capabilities</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div>
              <h3 className="text-xl font-bold text-gray-800 mb-4">Natural Language Understanding</h3>
              <p className="text-gray-600 mb-4">
                Our AI assistant comprehends complex requests, extracting relevant information like dates, 
                priorities, and categories from natural language input. Whether you say "Remind me to 
                call John tomorrow at 3pm" or "Add a high-priority task to buy groceries," the system 
                understands and acts appropriately.
              </p>
            </div>
            
            <div>
              <h3 className="text-xl font-bold text-gray-800 mb-4">Intelligent Task Organization</h3>
              <p className="text-gray-600 mb-4">
                Tasks are automatically categorized and prioritized based on context and keywords. 
                The system learns from your habits to suggest optimal due dates, estimate time 
                requirements, and group related tasks together for better organization.
              </p>
            </div>
            
            <div>
              <h3 className="text-xl font-bold text-gray-800 mb-4">Contextual Awareness</h3>
              <p className="text-gray-600 mb-4">
                The assistant remembers context from previous conversations, allowing for more 
                natural and efficient interactions. You can refer to previous tasks or continue 
                conversations without repeating information.
              </p>
            </div>
            
            <div>
              <h3 className="text-xl font-bold text-gray-800 mb-4">Adaptive Learning</h3>
              <p className="text-gray-600 mb-4">
                Over time, the system adapts to your preferences, work style, and routines. 
                It becomes more accurate at predicting your needs and suggesting helpful actions.
              </p>
            </div>
          </div>
        </div>

        <div className="card p-8 text-center">
          <h2 className="text-2xl font-bold text-gray-800 mb-4">Ready to Boost Your Productivity?</h2>
          <p className="text-gray-600 mb-6 max-w-2xl mx-auto">
            Join thousands of users who have transformed the way they manage tasks with our AI-powered assistant.
          </p>
          <div className="flex flex-col sm:flex-row justify-center gap-4">
            <Link 
              to="/demo" 
              className="px-6 py-3 bg-gradient-to-r from-indigo-500 to-purple-500 text-white font-bold rounded-lg hover:from-indigo-600 hover:to-purple-600 transition-all duration-300"
            >
              Try the Demo
            </Link>
            <Link 
              to="/signup" 
              className="px-6 py-3 bg-gradient-to-r from-green-500 to-teal-500 text-white font-bold rounded-lg hover:from-green-600 hover:to-teal-600 transition-all duration-300"
            >
              Get Started
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
};

export default FeaturesPage;