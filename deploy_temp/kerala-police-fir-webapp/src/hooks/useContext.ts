import { useState, useEffect, useCallback } from 'react';

export interface UserPreferences {
  language: 'english' | 'malayalam';
  expertise: 'beginner' | 'intermediate' | 'expert';
  role: 'officer' | 'supervisor' | 'admin';
  notifications: boolean;
  autoSuggestions: boolean;
}

export interface SessionContext {
  sessionId: string;
  startTime: string;
  lastActivity: string;
  messageCount: number;
  topics: string[];
  preferences: UserPreferences;
}

export const useContext = () => {
  const [preferences, setPreferences] = useState<UserPreferences>(() => {
    const saved = localStorage.getItem('userPreferences');
    return saved ? JSON.parse(saved) : {
      language: 'english',
      expertise: 'beginner',
      role: 'officer',
      notifications: true,
      autoSuggestions: true,
    };
  });

  const [sessionContext, setSessionContext] = useState<SessionContext>(() => {
    const sessionId = `session_${Date.now()}`;
    return {
      sessionId,
      startTime: new Date().toISOString(),
      lastActivity: new Date().toISOString(),
      messageCount: 0,
      topics: [],
      preferences,
    };
  });

  // Save preferences to localStorage
  useEffect(() => {
    localStorage.setItem('userPreferences', JSON.stringify(preferences));
    setSessionContext(prev => ({ ...prev, preferences }));
  }, [preferences]);

  // Update session activity
  const updateActivity = useCallback(() => {
    setSessionContext(prev => ({
      ...prev,
      lastActivity: new Date().toISOString(),
      messageCount: prev.messageCount + 1,
    }));
  }, []);

  // Add topic to session
  const addTopic = useCallback((topic: string) => {
    setSessionContext(prev => ({
      ...prev,
      topics: Array.from(new Set([...prev.topics, topic])),
    }));
  }, []);

  // Get context for AI
  const getContextForAI = useCallback(() => {
    return {
      sessionId: sessionContext.sessionId,
      userPreferences: preferences,
      sessionInfo: {
        messageCount: sessionContext.messageCount,
        topics: sessionContext.topics,
        startTime: sessionContext.startTime,
        lastActivity: sessionContext.lastActivity,
      },
    };
  }, [sessionContext, preferences]);

  // Update preferences
  const updatePreferences = useCallback((newPreferences: Partial<UserPreferences>) => {
    setPreferences(prev => ({ ...prev, ...newPreferences }));
  }, []);

  // Reset session
  const resetSession = useCallback(() => {
    const newSessionId = `session_${Date.now()}`;
    setSessionContext({
      sessionId: newSessionId,
      startTime: new Date().toISOString(),
      lastActivity: new Date().toISOString(),
      messageCount: 0,
      topics: [],
      preferences,
    });
  }, [preferences]);

  return {
    preferences,
    sessionContext,
    updateActivity,
    addTopic,
    getContextForAI,
    updatePreferences,
    resetSession,
  };
}; 