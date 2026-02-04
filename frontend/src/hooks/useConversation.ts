import { useState, useEffect } from 'react';
import { Message } from '../types'; // Assuming you have a types file

interface ConversationState {
  conversationId: number | null;
  messages: Message[];
  isLoading: boolean;
  error: string | null;
}

const useConversation = (userId: string) => {
  const [state, setState] = useState<ConversationState>({
    conversationId: null,
    messages: [],
    isLoading: false,
    error: null,
  });

  // Load conversation history if conversationId exists
  useEffect(() => {
    if (state.conversationId) {
      loadConversationHistory(state.conversationId);
    }
  }, [state.conversationId]);

  const loadConversationHistory = async (conversationId: number) => {
    setState(prev => ({ ...prev, isLoading: true, error: null }));
    
    try {
      // In a real implementation, this would fetch conversation history from the backend
      // const response = await chatService.getConversationHistory(userId, conversationId);
      // setState(prev => ({ ...prev, messages: response.messages, isLoading: false }));
      
      // For now, we'll just simulate loading
      setTimeout(() => {
        setState(prev => ({ ...prev, isLoading: false }));
      }, 500);
    } catch (error) {
      setState(prev => ({ 
        ...prev, 
        isLoading: false, 
        error: 'Failed to load conversation history' 
      }));
    }
  };

  const startNewConversation = () => {
    setState({
      conversationId: null,
      messages: [],
      isLoading: false,
      error: null,
    });
  };

  const addMessage = (message: Message) => {
    setState(prev => ({
      ...prev,
      messages: [...prev.messages, message],
    }));
  };

  const setConversationId = (id: number) => {
    setState(prev => ({
      ...prev,
      conversationId: id,
    }));
  };

  return {
    ...state,
    startNewConversation,
    addMessage,
    setConversationId,
    loadConversationHistory,
  };
};

export default useConversation;