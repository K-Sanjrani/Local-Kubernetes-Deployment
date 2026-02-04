// frontend/tests/ChatInterface.test.tsx
import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import { jest } from '@jest/globals';
import ChatInterface from '../src/components/ChatInterface';

// Mock the useConversation hook
jest.mock('../src/hooks/useConversation', () => ({
  __esModule: true,
  default: (userId: string) => ({
    conversationId: 1,
    messages: [
      { id: 1, role: 'user', content: 'Hello' },
      { id: 2, role: 'assistant', content: 'Hi there!' }
    ],
    isLoading: false,
    error: null,
    setConversationId: jest.fn(),
    addMessage: jest.fn(),
    startNewConversation: jest.fn(),
  })
}));

describe('ChatInterface Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders without crashing', () => {
    render(<ChatInterface />);
    expect(screen.getByPlaceholderText('Enter your user ID')).toBeInTheDocument();
  });

  test('displays messages', () => {
    render(<ChatInterface />);
    
    expect(screen.getByText('user: Hello')).toBeInTheDocument();
    expect(screen.getByText('assistant: Hi there!')).toBeInTheDocument();
  });

  test('allows user to type and submit a message', async () => {
    render(<ChatInterface />);
    
    const input = screen.getByPlaceholderText('Type your message...');
    const button = screen.getByText('Send');
    
    fireEvent.change(input, { target: { value: 'Test message' } });
    fireEvent.click(button);
    
    await waitFor(() => {
      expect(input).toHaveValue('');
    });
  });

  test('shows loading state', () => {
    // Temporarily override the mock to simulate loading
    jest.mock('../src/hooks/useConversation', () => ({
      __esModule: true,
      default: (userId: string) => ({
        conversationId: 1,
        messages: [],
        isLoading: true,
        error: null,
        setConversationId: jest.fn(),
        addMessage: jest.fn(),
        startNewConversation: jest.fn(),
      })
    }));
    
    render(<ChatInterface />);
    expect(screen.getByText('Loading...')).toBeInTheDocument();
  });
});