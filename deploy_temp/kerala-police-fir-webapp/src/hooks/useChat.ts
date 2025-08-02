import { useState, useCallback } from 'react';
import { ChatMessage } from '../utils/types';
import { chatAPI } from '../services/chatAPI';
import { useContext } from './useContext';

export const useChat = () => {
  const { 
    sessionContext, 
    updateActivity, 
    addTopic, 
    getContextForAI, 
    resetSession 
  } = useContext();

  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: '1',
      type: 'ai',
      text: `Hello! I am your AI Agent for Kerala Police FIR classification. I can help you with FIR processing, crime analysis, and police work. How can I assist you today?`,
      timestamp: new Date().toISOString(),
      suggestions: [
        "Classify an FIR",
        "Show me crime statistics", 
        "Help with investigation",
        "Explain the process"
      ],
      onSuggestionClick: (suggestion: string) => {
        // This will be set up in sendMessage
      }
    },
  ]);
  const [isLoading, setIsLoading] = useState(false);

  const sendMessage = useCallback(async (text: string) => {
    if (!text.trim()) return;

    setIsLoading(true);
    updateActivity(); // Update session activity

    // Add user message immediately
    const userMessage: ChatMessage = {
      id: Date.now().toString(),
      type: 'user',
      text,
      timestamp: new Date().toISOString(),
    };

    setMessages(prev => [...prev, userMessage]);

    try {
      // Get context for AI
      const context = getContextForAI();
      
      // Send to AI backend via chatAPI
      const response = await chatAPI.sendMessage({
        message: text,
        sessionId: context.sessionId,
        context: {
          previousMessages: messages.slice(-5), // Last 5 messages for context
          userPreferences: context.userPreferences,
          sessionInfo: context.sessionInfo,
        }
      });

      // Add topic based on message content
      const lowerText = text.toLowerCase();
      if (lowerText.includes('fir') || lowerText.includes('classify')) {
        addTopic('FIR Classification');
      }
      if (lowerText.includes('analysis') || lowerText.includes('pattern')) {
        addTopic('Crime Analysis');
      }
      if (lowerText.includes('investigation') || lowerText.includes('case')) {
        addTopic('Investigation');
      }

      // Add AI response
      const aiMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        type: 'ai',
        text: response.text,
        suggestions: response.suggestions,
        timestamp: new Date().toISOString(),
        onSuggestionClick: (suggestion: string) => {
          sendMessage(suggestion);
        }
      };

      setMessages(prev => [...prev, aiMessage]);

    } catch (error) {
      console.error('Chat API error:', error);
      
      // Add error message
      const errorMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        type: 'error',
        text: 'Sorry, I encountered an error. Please try again.',
        timestamp: new Date().toISOString(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  }, [messages, updateActivity, addTopic, getContextForAI]);

  const clearChat = useCallback(() => {
    resetSession(); // Reset session context
    setMessages([
      {
        id: Date.now().toString(),
        type: 'ai',
        text: 'Chat cleared. How can I help you?',
        timestamp: new Date().toISOString(),
        suggestions: [
          "Classify an FIR",
          "Show me crime statistics", 
          "Help with investigation",
          "Explain the process"
        ],
        onSuggestionClick: (suggestion: string) => {
          sendMessage(suggestion);
        }
      },
    ]);
  }, [sendMessage, resetSession]);

  return {
    messages,
    sendMessage,
    isLoading,
    sessionId: sessionContext.sessionId,
    clearChat,
    sessionContext,
  };
}; 