import React, { useState } from 'react';
import { Link } from 'react-router-dom';

const DemoPage = () => {
  const [demoStep, setDemoStep] = useState(0);
  const [demoMessages, setDemoMessages] = useState([]);
  const [userInput, setUserInput] = useState('');

  const demoSteps = [
    {
      title: "Welcome to Todo Chatbot!",
      description: "Our AI-powered assistant helps you manage tasks with natural language.",
      action: "Try saying: 'Add a task to buy groceries'"
    },
    {
      title: "Smart Task Recognition",
      description: "Our system understands natural language and extracts task details.",
      action: "Try saying: 'Set a reminder to call mom tomorrow at 3pm'"
    },
    {
      title: "Task Management",
      description: "View, update, and organize your tasks effortlessly.",
      action: "Try saying: 'Show me my tasks'"
    },
    {
      title: "Task Completion",
      description: "Mark tasks as complete with simple commands.",
      action: "Try saying: 'Mark task 1 as complete'"
    }
  ];

  const handleDemoAction = (action) => {
    setUserInput(action);
    const newMessage = {
      id: Date.now(),
      role: 'user',
      content: action
    };
    setDemoMessages(prev => [...prev, newMessage]);
    
    // Simulate AI response
    setTimeout(() => {
      const aiResponse = {
        id: Date.now() + 1,
        role: 'assistant',
        content: getSimulatedResponse(action)
      };
      setDemoMessages(prev => [...prev, aiResponse]);
    }, 1000);
  };

  const getSimulatedResponse = (input) => {
    if (input.toLowerCase().includes('add') || input.toLowerCase().includes('create')) {
      return "I've added the task 'Buy groceries' to your list. You can view it anytime by asking 'Show me my tasks'.";
    } else if (input.toLowerCase().includes('show') || input.toLowerCase().includes('view')) {
      return "Here are your tasks:\n1. Buy groceries [Incomplete]\n2. Call mom [Incomplete]\n3. Finish report [Complete]";
    } else if (input.toLowerCase().includes('complete') || input.toLowerCase().includes('done')) {
      return "I've marked task 1 as complete. Great job!";
    } else if (input.toLowerCase().includes('reminder')) {
      return "I've created a reminder to call mom tomorrow at 3pm. I'll notify you when it's time.";
    } else {
      return "I understand your request. How else can I help you with your tasks today?";
    }
  };

  const nextStep = () => {
    if (demoStep < demoSteps.length - 1) {
      setDemoStep(demoStep + 1);
    }
  };

  const prevStep = () => {
    if (demoStep > 0) {
      setDemoStep(demoStep - 1);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-indigo-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-4">
            Todo Chatbot <span className="text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-indigo-600">Demo</span>
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Experience the power of AI-powered task management with natural language processing
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-12">
          <div className="card p-6">
            <h2 className="text-2xl font-bold text-gray-800 mb-4">Demo Steps</h2>
            <div className="space-y-4">
              {demoSteps.map((step, index) => (
                <div 
                  key={index} 
                  className={`p-4 rounded-xl cursor-pointer transition-all duration-300 ${
                    demoStep === index 
                      ? 'bg-gradient-to-r from-purple-500 to-indigo-500 text-white shadow-lg transform scale-105' 
                      : 'bg-gray-100 hover:bg-gray-200'
                  }`}
                  onClick={() => setDemoStep(index)}
                >
                  <h3 className="font-bold text-lg">{step.title}</h3>
                  <p className={`${demoStep === index ? 'text-white/90' : 'text-gray-600'}`}>
                    {step.description}
                  </p>
                </div>
              ))}
            </div>
            
            <div className="flex justify-between mt-6">
              <button 
                onClick={prevStep}
                disabled={demoStep === 0}
                className={`px-4 py-2 rounded-lg ${
                  demoStep === 0 
                    ? 'bg-gray-300 text-gray-500 cursor-not-allowed' 
                    : 'bg-gradient-to-r from-purple-500 to-indigo-500 text-white hover:from-purple-600 hover:to-indigo-600'
                }`}
              >
                Previous
              </button>
              
              <button 
                onClick={nextStep}
                disabled={demoStep === demoSteps.length - 1}
                className={`px-4 py-2 rounded-lg ${
                  demoStep === demoSteps.length - 1
                    ? 'bg-gray-300 text-gray-500 cursor-not-allowed' 
                    : 'bg-gradient-to-r from-purple-500 to-indigo-500 text-white hover:from-purple-600 hover:to-indigo-600'
                }`}
              >
                Next
              </button>
            </div>
          </div>

          <div className="card p-6">
            <h2 className="text-2xl font-bold text-gray-800 mb-4">Current Step: {demoSteps[demoStep].title}</h2>
            <p className="text-gray-600 mb-6">{demoSteps[demoStep].description}</p>
            
            <button
              onClick={() => handleDemoAction(demoSteps[demoStep].action)}
              className="w-full bg-gradient-to-r from-green-500 to-teal-500 text-white py-3 px-6 rounded-xl font-semibold hover:from-green-600 hover:to-teal-600 transition-all duration-300 transform hover:scale-105"
            >
              {demoSteps[demoStep].action}
            </button>
          </div>
        </div>

        <div className="card p-6 mb-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-4">Live Demo Chat</h2>
          
          <div className="bg-gray-50 rounded-xl p-4 h-96 overflow-y-auto mb-4">
            {demoMessages.length === 0 ? (
              <div className="h-full flex items-center justify-center text-gray-500">
                <p>Start the demo by clicking one of the action buttons above</p>
              </div>
            ) : (
              <div className="space-y-4">
                {demoMessages.map((msg) => (
                  <div 
                    key={msg.id} 
                    className={`p-4 rounded-xl max-w-3xl ${
                      msg.role === 'user' 
                        ? 'bg-gradient-to-r from-purple-500 to-indigo-500 text-white ml-auto' 
                        : 'bg-gradient-to-r from-green-500 to-teal-500 text-white mr-auto'
                    }`}
                  >
                    <div className="font-semibold capitalize">{msg.role}:</div>
                    <div>{msg.content}</div>
                  </div>
                ))}
              </div>
            )}
          </div>
          
          <div className="flex gap-2">
            <input
              type="text"
              value={userInput}
              onChange={(e) => setUserInput(e.target.value)}
              placeholder="Type your command here..."
              className="flex-1 p-3 border border-gray-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-purple-500"
            />
            <button
              onClick={() => handleDemoAction(userInput)}
              className="bg-gradient-to-r from-purple-500 to-indigo-500 text-white px-6 py-3 rounded-xl font-semibold hover:from-purple-600 hover:to-indigo-600 transition-all duration-300"
            >
              Send
            </button>
          </div>
        </div>

        <div className="card p-6">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Key Features</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-6 rounded-xl border border-blue-100">
              <div className="text-4xl mb-4">🤖</div>
              <h3 className="text-xl font-bold text-gray-800 mb-2">AI-Powered</h3>
              <p className="text-gray-600">Natural language processing to understand your commands</p>
            </div>
            
            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-6 rounded-xl border border-green-100">
              <div className="text-4xl mb-4">💬</div>
              <h3 className="text-xl font-bold text-gray-800 mb-2">Conversational</h3>
              <p className="text-gray-600">Chat naturally with the assistant to manage tasks</p>
            </div>
            
            <div className="bg-gradient-to-br from-purple-50 to-violet-50 p-6 rounded-xl border border-purple-100">
              <div className="text-4xl mb-4">⚡</div>
              <h3 className="text-xl font-bold text-gray-800 mb-2">Efficient</h3>
              <p className="text-gray-600">Quickly add, update, and manage tasks with simple commands</p>
            </div>
          </div>
        </div>

        <div className="text-center mt-12">
          <Link 
            to="/chat" 
            className="inline-block bg-gradient-to-r from-purple-500 to-indigo-500 text-white px-8 py-4 rounded-xl font-bold text-lg hover:from-purple-600 hover:to-indigo-600 transition-all duration-300 transform hover:scale-105"
          >
            Start Using Todo Chatbot
          </Link>
        </div>
      </div>
    </div>
  );
};

export default DemoPage;