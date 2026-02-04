import React from 'react';
import { Link } from 'react-router-dom';

const AboutPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-indigo-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-4">
            About <span className="text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-indigo-600">Todo Chatbot</span>
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Revolutionizing task management with AI-powered natural language processing
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12">
          <div className="card p-6">
            <h2 className="text-2xl font-bold text-gray-800 mb-4">Our Mission</h2>
            <p className="text-gray-600 mb-4">
              At Todo Chatbot, we believe that managing tasks should be as natural as having a conversation. 
              Our mission is to eliminate the friction between you and your productivity by leveraging 
              cutting-edge AI technology to understand and execute your commands in plain English.
            </p>
            <p className="text-gray-600">
              We're committed to helping individuals and teams achieve more by simplifying the task 
              management process and making it accessible to everyone, regardless of their technical expertise.
            </p>
          </div>

          <div className="card p-6">
            <h2 className="text-2xl font-bold text-gray-800 mb-4">Why Choose Us</h2>
            <ul className="space-y-3">
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-600"><strong>Natural Language Processing:</strong> Talk to your tasks like a friend</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-600"><strong>AI-Powered Intelligence:</strong> Smart task categorization and suggestions</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-600"><strong>Seamless Integration:</strong> Works across all your devices</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-600"><strong>Privacy Focused:</strong> Your data stays secure and private</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-600"><strong>Always Available:</strong> 24/7 assistance for your productivity needs</span>
              </li>
            </ul>
          </div>
        </div>

        <div className="card p-8 mb-12 text-center">
          <h2 className="text-3xl font-bold text-gray-800 mb-6">Revolutionary Features</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-6 rounded-xl border border-blue-100">
              <div className="text-4xl mb-4">🤖</div>
              <h3 className="text-xl font-bold text-gray-800 mb-2">AI-Powered Assistance</h3>
              <p className="text-gray-600">Our advanced AI understands context, priorities, and deadlines in natural language</p>
            </div>
            
            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-6 rounded-xl border border-green-100">
              <div className="text-4xl mb-4">💬</div>
              <h3 className="text-xl font-bold text-gray-800 mb-2">Conversational Interface</h3>
              <p className="text-gray-600">Simply tell us what to do - no complex interfaces or learning curves</p>
            </div>
            
            <div className="bg-gradient-to-br from-purple-50 to-violet-50 p-6 rounded-xl border border-purple-100">
              <div className="text-4xl mb-4">⚡</div>
              <h3 className="text-xl font-bold text-gray-800 mb-2">Instant Productivity</h3>
              <p className="text-gray-600">Add, update, and manage tasks faster than ever before</p>
            </div>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-3xl font-bold text-gray-800 mb-6 text-center">How It Works</h2>
          
          <div className="space-y-8">
            <div className="flex flex-col md:flex-row items-center gap-6">
              <div className="md:w-1/3 text-center">
                <div className="bg-gradient-to-r from-purple-500 to-indigo-500 text-white w-16 h-16 rounded-full flex items-center justify-center text-xl font-bold mx-auto">1</div>
              </div>
              <div className="md:w-2/3">
                <h3 className="text-xl font-bold text-gray-800 mb-2">Speak Naturally</h3>
                <p className="text-gray-600">
                  Tell our AI assistant what you need to do in plain English. No special commands or syntax required. 
                  Just say things like "Remind me to call John tomorrow at 3pm" or "Add a task to buy groceries."
                </p>
              </div>
            </div>
            
            <div className="flex flex-col md:flex-row items-center gap-6">
              <div className="md:w-1/3 text-center">
                <div className="bg-gradient-to-r from-purple-500 to-indigo-500 text-white w-16 h-16 rounded-full flex items-center justify-center text-xl font-bold mx-auto">2</div>
              </div>
              <div className="md:w-2/3">
                <h3 className="text-xl font-bold text-gray-800 mb-2">AI Processes Your Request</h3>
                <p className="text-gray-600">
                  Our intelligent system understands the context, extracts important details like dates, 
                  priorities, and categories, then organizes your tasks accordingly. It learns from your 
                  preferences to become more accurate over time.
                </p>
              </div>
            </div>
            
            <div className="flex flex-col md:flex-row items-center gap-6">
              <div className="md:w-1/3 text-center">
                <div className="bg-gradient-to-r from-purple-500 to-indigo-500 text-white w-16 h-16 rounded-full flex items-center justify-center text-xl font-bold mx-auto">3</div>
              </div>
              <div className="md:w-2/3">
                <h3 className="text-xl font-bold text-gray-800 mb-2">Manage Effortlessly</h3>
                <p className="text-gray-600">
                  View, update, and manage your tasks through our intuitive interface or continue 
                  using natural language. The AI assistant remembers your context and helps you 
                  stay on top of your responsibilities.
                </p>
              </div>
            </div>
          </div>
        </div>

        <div className="text-center">
          <Link 
            to="/demo" 
            className="inline-block bg-gradient-to-r from-purple-500 to-indigo-500 text-white px-8 py-4 rounded-xl font-bold text-lg hover:from-purple-600 hover:to-indigo-600 transition-all duration-300 transform hover:scale-105 mr-4"
          >
            Try the Demo
          </Link>
          <Link 
            to="/signup" 
            className="inline-block bg-gradient-to-r from-green-500 to-teal-500 text-white px-8 py-4 rounded-xl font-bold text-lg hover:from-green-600 hover:to-teal-600 transition-all duration-300 transform hover:scale-105"
          >
            Get Started
          </Link>
        </div>
      </div>
    </div>
  );
};

export default AboutPage;