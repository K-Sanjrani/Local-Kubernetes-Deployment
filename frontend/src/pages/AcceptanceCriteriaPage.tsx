import React from 'react';
import { Link } from 'react-router-dom';

const AcceptanceCriteriaPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-teal-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-4">
            Acceptance <span className="text-transparent bg-clip-text bg-gradient-to-r from-green-600 to-teal-600">Criteria</span>
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Comprehensive validation requirements for the Todo Chatbot application
          </p>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">User Authentication & Authorization</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-5 rounded-lg border border-blue-100">
              <h3 className="font-bold text-lg text-gray-800 mb-3">Registration & Login</h3>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Users can register new accounts</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Users can login with email/password</span>
                </li>
              </ul>
            </div>
            
            <div className="bg-gradient-to-br from-purple-50 to-violet-50 p-5 rounded-lg border border-purple-100">
              <h3 className="font-bold text-lg text-gray-800 mb-3">Session Management</h3>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Users can logout and sessions are cleared</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Session management works (multiple devices, timeout)</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Tokens refresh properly before expiration</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Security & Access Control</h2>
          
          <div className="grid grid-cols-1 gap-6">
            <div className="bg-gradient-to-br from-red-50 to-orange-50 p-5 rounded-lg border border-red-100">
              <h3 className="font-bold text-lg text-gray-800 mb-3">Endpoint Protection</h3>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Protected endpoints reject unauthenticated requests</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Users can only access their own tasks and conversations</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Chat interface requires authentication</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">AI-Powered Task Management</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-5 rounded-lg border border-green-100">
              <h3 className="font-bold text-lg text-gray-800 mb-3">Natural Language Processing</h3>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">All CRUD todo operations work via natural language only (authenticated)</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Each user intent maps to the correct MCP tool</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Ambiguous references resolve via list_tasks before mutation</span>
                </li>
              </ul>
            </div>
            
            <div className="bg-gradient-to-br from-yellow-50 to-amber-50 p-5 rounded-lg border border-yellow-100">
              <h3 className="font-bold text-lg text-gray-800 mb-3">System Architecture</h3>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">MCP tools are stateless and database-backed</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Chat API is stateless per request</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Data Persistence & Response Handling</h2>
          
          <div className="grid grid-cols-1 gap-6">
            <div className="bg-gradient-to-br from-indigo-50 to-purple-50 p-5 rounded-lg border border-indigo-100">
              <h3 className="font-bold text-lg text-gray-800 mb-3">Persistence & Communication</h3>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Conversation and message history persist correctly</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">Tool calls are returned in chat responses</span>
                </li>
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span className="text-gray-700">No manual code written outside Claude Code runs</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        <div className="card p-8 mb-12">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Auth-Specific Validation</h2>
          
          <div className="bg-gradient-to-br from-gray-50 to-slate-50 p-6 rounded-lg border border-gray-100">
            <h3 className="font-bold text-lg text-gray-800 mb-4">Validation Tasks</h3>
            <ul className="space-y-3 mb-6">
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Test user registration with valid/invalid credentials</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Test login flow and token issuance</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Verify protected endpoints reject requests without valid tokens</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Test that users cannot access other users' data</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Verify logout clears session properly</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Test token refresh mechanism</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Verify session timeout works correctly</span>
              </li>
              <li className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span className="text-gray-700">Test concurrent sessions from multiple devices</span>
              </li>
            </ul>
            
            <h3 className="font-bold text-lg text-gray-800 mb-4">Output Requirements</h3>
            <ul className="space-y-2">
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-700">Authentication validation report</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-700">PASS/FAIL for each auth acceptance item</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-700">Security vulnerability checks performed</span>
              </li>
              <li className="flex items-start">
                <span className="text-green-500 mr-2">✓</span>
                <span className="text-gray-700">Recommendations for improvements</span>
              </li>
            </ul>
          </div>
        </div>

        <div className="text-center">
          <div className="mb-8">
            <h3 className="text-xl font-bold text-gray-800 mb-4">Implementation Notes</h3>
            <p className="text-gray-600 max-w-3xl mx-auto">
              The system maintains statelessness while adding necessary security layers. 
              All authentication logic is implemented via Claude Code, using MCP tools for operations, 
              and maintaining agentic behavior.
            </p>
          </div>
          <div className="flex flex-col sm:flex-row justify-center gap-4">
            <Link 
              to="/demo" 
              className="px-6 py-3 bg-gradient-to-r from-green-500 to-teal-500 text-white font-bold rounded-lg hover:from-green-600 hover:to-teal-600 transition-all duration-300"
            >
              Try the Demo
            </Link>
            <Link 
              to="/technical-overview" 
              className="px-6 py-3 bg-gradient-to-r from-blue-500 to-indigo-500 text-white font-bold rounded-lg hover:from-blue-600 hover:to-indigo-600 transition-all duration-300"
            >
              Technical Overview
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AcceptanceCriteriaPage;