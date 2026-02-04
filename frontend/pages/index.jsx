// frontend/src/pages/index.jsx
import React from 'react';
import Head from 'next/head';
import Link from 'next/link';

const HomePage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <Head>
        <title>Todo App - Home</title>
        <meta name="description" content="Manage your tasks efficiently" />
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
      </Head>

      {/* Navigation */}
      <nav className="flex items-center justify-between p-6">
        <div className="flex items-center">
          <div className="bg-indigo-600 w-10 h-10 rounded-lg flex items-center justify-center">
            <span className="text-white font-bold text-xl">T</span>
          </div>
          <span className="ml-3 text-xl font-semibold text-gray-800">TaskMaster</span>
        </div>
        <div className="hidden md:flex space-x-8">
          <Link href="/" className="text-gray-600 hover:text-indigo-600 font-medium">Home</Link>
          <Link href="/features" className="text-gray-600 hover:text-indigo-600 font-medium">Features</Link>
          <Link href="/about" className="text-gray-600 hover:text-indigo-600 font-medium">About</Link>
        </div>
        <div className="flex space-x-4">
          <Link href="/login" className="px-4 py-2 text-indigo-600 font-medium hover:text-indigo-800 transition-colors">Sign In</Link>
          <Link href="/signup" className="px-4 py-2 bg-indigo-600 text-white font-medium rounded-lg hover:bg-indigo-700 transition-colors">Get Started</Link>
        </div>
      </nav>

      {/* Hero Section */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-20 pb-16">
        <div className="text-center">
          <h1 className="text-5xl md:text-6xl font-extrabold text-gray-900 mb-6 leading-tight">
            Take Control of Your <span className="text-indigo-600">Tasks</span>
          </h1>
          <p className="mt-6 max-w-2xl mx-auto text-xl text-gray-600 mb-10">
            A beautifully designed todo application to help you stay organized, boost productivity, and achieve your goals.
          </p>
          <div className="flex flex-col sm:flex-row justify-center gap-4">
            <Link href="/signup" className="px-8 py-4 bg-gradient-to-r from-indigo-600 to-purple-600 text-white font-bold rounded-xl shadow-lg hover:shadow-xl transform hover:-translate-y-1 transition-all duration-300 text-lg">
              Get Started - It's Free
            </Link>
            <Link href="/demo" className="px-8 py-4 bg-white text-indigo-600 font-bold rounded-xl shadow-lg hover:shadow-xl border border-indigo-100 transform hover:-translate-y-1 transition-all duration-300 text-lg">
              View Demo
            </Link>
          </div>
        </div>

        {/* Hero Image/Illustration */}
        <div className="mt-20 max-w-5xl mx-auto">
          <div className="bg-white rounded-2xl shadow-xl p-2 border border-gray-100">
            <div className="bg-gray-200 border-2 border-dashed rounded-xl w-full h-96 flex items-center justify-center text-gray-500">
              Todo App Interface Preview
            </div>
          </div>
        </div>

        {/* Features Section */}
        <div className="mt-24">
          <h2 className="text-3xl font-bold text-center text-gray-800 mb-16">Powerful Features for Maximum Productivity</h2>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="bg-white p-8 rounded-2xl shadow-lg border border-gray-50 hover:shadow-xl transition-shadow">
              <div className="w-14 h-14 bg-indigo-100 rounded-lg flex items-center justify-center mb-6">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Smart Organization</h3>
              <p className="text-gray-600">
                Categorize and prioritize your tasks with our intuitive tagging and sorting system.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-lg border border-gray-50 hover:shadow-xl transition-shadow">
              <div className="w-14 h-14 bg-green-100 rounded-lg flex items-center justify-center mb-6">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
                </svg>
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Secure & Private</h3>
              <p className="text-gray-600">
                Your data is encrypted and securely stored with industry-standard security protocols.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-lg border border-gray-50 hover:shadow-xl transition-shadow">
              <div className="w-14 h-14 bg-purple-100 rounded-lg flex items-center justify-center mb-6">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-purple-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Sync Across Devices</h3>
              <p className="text-gray-600">
                Access your tasks from anywhere with seamless synchronization across all your devices.
              </p>
            </div>
          </div>
        </div>

        {/* Testimonial Section */}
        <div className="mt-24 bg-gradient-to-r from-indigo-500 to-purple-600 rounded-3xl p-10 text-white">
          <div className="max-w-3xl mx-auto text-center">
            <svg className="mx-auto h-12 w-12 text-indigo-200" fill="currentColor" viewBox="0 0 24 24">
              <path d="M14.017 21v-7.391c0-5.704 3.731-9.57 8.983-10.609l.995 2.151c-2.432.917-3.995 3.638-3.995 5.849h4v10h-9.983zm-14.017 0v-7.391c0-5.704 3.748-9.57 9-10.609l.996 2.151c-2.433.917-3.996 3.638-3.996 5.849h3.983v10h-9.983z" />
            </svg>
            <blockquote className="mt-8">
              <p className="text-xl font-medium">
                "TaskMaster has transformed how I manage my daily tasks. I've become 3x more productive since I started using it!"
              </p>
            </blockquote>
            <p className="mt-6 text-indigo-200 font-medium">
              Sarah Johnson, Product Manager
            </p>
          </div>
        </div>

        {/* CTA Section */}
        <div className="mt-24 text-center">
          <h2 className="text-3xl font-bold text-gray-800 mb-6">Ready to boost your productivity?</h2>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto mb-10">
            Join thousands of users who have transformed their workflow with our intuitive task management system.
          </p>
          <Link href="/signup" className="inline-block px-8 py-4 bg-gradient-to-r from-indigo-600 to-purple-600 text-white font-bold rounded-xl shadow-lg hover:shadow-xl transform hover:-translate-y-1 transition-all duration-300 text-lg">
            Start Your Free Trial
          </Link>
        </div>
      </main>

      {/* Footer */}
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
              <Link href="/privacy" className="text-gray-500 hover:text-gray-700">Privacy Policy</Link>
              <Link href="/terms" className="text-gray-500 hover:text-gray-700">Terms of Service</Link>
              <Link href="/contact" className="text-gray-500 hover:text-gray-700">Contact</Link>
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