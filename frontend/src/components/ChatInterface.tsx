import React, { useState, useEffect } from 'react';
import useConversation from '../hooks/useConversation';
import { Message } from '../types';

const ChatInterface = () => {
  const [userId, setUserId] = useState<string>('');
  const {
    conversationId,
    messages,
    isLoading,
    error,
    setConversationId,
    addMessage,
    startNewConversation
  } = useConversation(userId);

  const [input, setInput] = useState<string>('');

  // Function to send message to our backend
  const sendMessageToBackend = async (message: string) => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/${userId}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: message,
          conversation_id: conversationId || undefined
        }),
      });

      const data = await response.json();

      // Update conversation ID if it's the first message
      if (!conversationId) {
        setConversationId(data.conversation_id);
      }

      // Add the AI response to our messages
      addMessage({
        id: Date.now(),
        role: 'assistant',
        content: data.response
      });

      return data;
    } catch (error) {
      console.error('Error sending message:', error);
      throw error;
    }
  };

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!input.trim()) return;

    // Add user message to UI immediately
    const userMessage: Message = {
      id: Date.now(),
      role: 'user',
      content: input
    };
    addMessage(userMessage);

    // Clear input
    const userInput = input;
    setInput('');

    try {
      // Send to backend
      await sendMessageToBackend(userInput);
    } catch (error) {
      // Handle error - maybe show an error message to the user
      console.error('Failed to send message:', error);
      addMessage({
        id: Date.now(),
        role: 'assistant',
        content: 'Sorry, I encountered an error. Please try again.'
      });
    }
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setInput(e.target.value);
  };

  return (
    <div className="chat-container">
      <div className="user-setup">
        <input
          type="text"
          value={userId}
          onChange={(e) => setUserId(e.target.value)}
          placeholder="Enter your user ID"
        />
        <button onClick={startNewConversation}>New Conversation</button>
      </div>

      {error && <div className="error">{error}</div>}
      {isLoading && <div className="loading">Loading...</div>}

      <div className="chat-messages">
        {messages.map((msg) => (
          <div key={msg.id} className={`message ${msg.role}`}>
            <strong>{msg.role}: </strong>
            {msg.content}
          </div>
        ))}
      </div>

      <form onSubmit={onSubmit} className="chat-input-form">
        <input
          value={input}
          placeholder="Type your message..."
          onChange={handleInputChange}
          disabled={isLoading}
        />
        <button type="submit" disabled={isLoading}>Send</button>
      </form>
    </div>
  );
};

export default ChatInterface;