import React from 'react';
import { Link } from 'react-router-dom';

const TechnicalOverviewPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-blue-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-4">
            Technical <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-indigo-600">Architecture</span>
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Comprehensive overview of the Todo Chatbot's development phases and implementation
          </p>
        </div>

        <div className="mb-12 card p-6">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Development Phases</h2>
          <p className="text-gray-600 text-center mb-8">
            Our Todo Chatbot follows a structured development approach with six distinct phases
          </p>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-6 rounded-xl border border-blue-100">
              <h3 className="text-xl font-bold text-gray-800 mb-3">Foundation & Authentication</h3>
              <p className="text-gray-600 mb-2"><span className="font-semibold">Phase A:</span> Initialize FastAPI backend with Better Auth middleware</p>
              <p className="text-gray-600 mb-2">Configure Neon PostgreSQL and SQLModel schemas</p>
              <p className="text-gray-600"><span className="font-semibold">NEW:</span> Set up Better Auth authentication endpoints (login, logout, session management)</p>
            </div>
            
            <div className="bg-gradient-to-br from-purple-50 to-violet-50 p-6 rounded-xl border border-purple-100">
              <h3 className="text-xl font-bold text-gray-800 mb-3">MCP Server & Tools</h3>
              <p className="text-gray-600 mb-2"><span className="font-semibold">Phase B:</span> Initialize MCP server using Official MCP SDK</p>
              <p className="text-gray-600 mb-2">Implement all task tools with strict schema validation</p>
              <p className="text-gray-600"><span className="font-semibold">NEW:</span> Add auth context propagation to MCP tools</p>
            </div>
            
            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-6 rounded-xl border border-green-100">
              <h3 className="text-xl font-bold text-gray-800 mb-3">AI Agent & Integration</h3>
              <p className="text-gray-600 mb-2"><span className="font-semibold">Phase C:</span> Define agent instructions aligned with Behavior Rules</p>
              <p className="text-gray-600 mb-2">Register MCP tools with the agent</p>
              <p className="text-gray-600">Implement runner to handle tool invocation and responses</p>
            </div>
            
            <div className="bg-gradient-to-br from-yellow-50 to-amber-50 p-6 rounded-xl border border-yellow-100">
              <h3 className="text-xl font-bold text-gray-800 mb-3">API & Chat Implementation</h3>
              <p className="text-gray-600 mb-2"><span className="font-semibold">Phase D:</span> Implement /api/{'{user_id}'}/chat endpoint with auth validation</p>
              <p className="text-gray-600 mb-2">Persist conversations and messages</p>
              <p className="text-gray-600"><span className="font-semibold">NEW:</span> Add auth-protected endpoints for user sessions</p>
            </div>
          </div>
        </div>

        <div className="card p-6 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Frontend & Authentication Integration</h2>
          
          <div className="grid grid-cols-1 gap-6">
            <div className="bg-gradient-to-br from-indigo-50 to-purple-50 p-6 rounded-xl border border-indigo-100">
              <h3 className="text-xl font-bold text-gray-800 mb-3">Phase E: Frontend Integration</h3>
              <ul className="list-disc pl-6 text-gray-600 space-y-2">
                <li>Connect ChatKit UI to chat endpoint</li>
                <li>Display assistant responses and tool calls</li>
                <li><span className="font-semibold">NEW:</span> Implement login/logout UI with Better Auth</li>
              </ul>
            </div>
            
            <div className="bg-gradient-to-br from-red-50 to-orange-50 p-6 rounded-xl border border-red-100">
              <h3 className="text-xl font-bold text-gray-800 mb-3">Phase F: Auth Flow Integration</h3>
              <ul className="list-disc pl-6 text-gray-600 space-y-2">
                <li><span className="font-semibold">NEW:</span> Integrate Better Auth with frontend</li>
                <li><span className="font-semibold">NEW:</span> Protect all API endpoints with authentication</li>
                <li><span className="font-semibold">NEW:</span> Implement session management and token refresh</li>
              </ul>
            </div>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-4 text-center">Technical Highlights</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="text-center p-4">
              <div className="text-3xl mb-3">🔐</div>
              <h3 className="font-bold text-gray-800 mb-2">Secure Authentication</h3>
              <p className="text-gray-600">Better Auth integration with session management and token refresh</p>
            </div>
            
            <div className="text-center p-4">
              <div className="text-3xl mb-3">🤖</div>
              <h3 className="font-bold text-gray-800 mb-2">AI-Powered Agent</h3>
              <p className="text-gray-600">OpenAI Assistant with MCP tools for task management</p>
            </div>
            
            <div className="text-center p-4">
              <div className="text-3xl mb-3">⚡</div>
              <h3 className="font-bold text-gray-800 mb-2">Modern Tech Stack</h3>
              <p className="text-gray-600">FastAPI, React, PostgreSQL, and MCP SDK integration</p>
            </div>
          </div>
          
          <div className="bg-blue-50 border border-blue-100 rounded-xl p-6">
            <h3 className="font-bold text-blue-800 mb-3">Architecture Benefits</h3>
            <ul className="list-disc pl-6 text-blue-700 space-y-1">
              <li>Scalable microservice architecture with MCP tools</li>
              <li>Secure authentication with Better Auth</li>
              <li>Real-time conversation persistence</li>
              <li>AI-powered natural language processing</li>
              <li>Cross-platform compatibility</li>
            </ul>
          </div>
        </div>

        <div className="text-center">
          <Link 
            to="/about" 
            className="inline-block bg-gradient-to-r from-blue-500 to-indigo-500 text-white px-6 py-3 rounded-xl font-bold hover:from-blue-600 hover:to-indigo-600 transition-all duration-300 mr-4"
          >
            Learn More About Us
          </Link>
          <Link 
            to="/demo" 
            className="inline-block bg-gradient-to-r from-green-500 to-teal-500 text-white px-6 py-3 rounded-xl font-bold hover:from-green-600 hover:to-teal-600 transition-all duration-300"
          >
            Try the Demo
          </Link>
        </div>
      </div>
    </div>
  );
};

export default TechnicalOverviewPage;