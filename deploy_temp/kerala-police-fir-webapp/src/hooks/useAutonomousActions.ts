import { useState, useCallback } from 'react';
import { AutonomousAction } from '../components/chat/AutonomousActions';

export const useAutonomousActions = () => {
  const [actions, setActions] = useState<AutonomousAction[]>([]);
  const [visible, setVisible] = useState(false);

  // Generate autonomous actions based on user interactions
  const generateActions = useCallback((context: {
    messages: any[];
    userPreferences: any;
    sessionInfo: any;
  }) => {
    const newActions: AutonomousAction[] = [];
    const { messages, userPreferences, sessionInfo } = context;

    // Analyze recent messages for action triggers
    const recentMessages = messages.slice(-5);
    const messageText = recentMessages.map(m => m.text).join(' ').toLowerCase();

    // Stolen bag specific actions
    if (messageText.includes('stolen') && messageText.includes('bag')) {
      if (!actions.find(a => a.type === 'fir_classification' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_1`,
          type: 'fir_classification',
          title: 'Classify Stolen Bag FIR',
          description: 'I can help you classify this stolen bag case as theft under IPC Section 378. I\'ll extract location, time, items stolen, and value for proper documentation.',
          priority: 'urgent',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'stolen_bag_detected', crimeType: 'theft' }
        });
      }
      
      if (!actions.find(a => a.type === 'investigation' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_2`,
          type: 'investigation',
          title: 'Stolen Bag Investigation Plan',
          description: 'I can help you create an investigation plan for your stolen bag case, including CCTV review, witness interviews, and recovery strategies.',
          priority: 'high',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'stolen_bag_investigation' }
        });
      }
    }

    // FIR Classification suggestions
    if (messageText.includes('fir') || messageText.includes('classify') || messageText.includes('crime')) {
      if (!actions.find(a => a.type === 'fir_classification' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_3`,
          type: 'fir_classification',
          title: 'Classify New FIR',
          description: 'I can help you classify a new FIR. Please provide the FIR text and I\'ll analyze it for crime type, entities, and provide recommendations.',
          priority: 'high',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'user_mentioned_fir' }
        });
      }
    }

    // Analytics suggestions
    if (messageText.includes('analysis') || messageText.includes('pattern') || messageText.includes('trend') || messageText.includes('statistics')) {
      if (!actions.find(a => a.type === 'analytics' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_4`,
          type: 'analytics',
          title: 'Generate Crime Analytics',
          description: 'I can analyze crime patterns and provide insights. Let me generate a comprehensive analysis report for you.',
          priority: 'medium',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'user_mentioned_analytics' }
        });
      }
    }

    // Investigation suggestions
    if (messageText.includes('investigation') || messageText.includes('case') || messageText.includes('evidence')) {
      if (!actions.find(a => a.type === 'investigation' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_5`,
          type: 'investigation',
          title: 'Investigation Planning',
          description: 'I can help you plan investigations, allocate resources, and suggest investigation strategies based on case details.',
          priority: 'high',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'user_mentioned_investigation' }
        });
      }
    }

    // Proactive recommendations based on user role
    if (userPreferences?.role === 'supervisor' || userPreferences?.role === 'admin') {
      if (!actions.find(a => a.type === 'recommendation' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_6`,
          type: 'recommendation',
          title: 'Performance Review',
          description: 'As a supervisor, I can help you review team performance, analyze case outcomes, and suggest improvements.',
          priority: 'medium',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'supervisor_role_detected' }
        });
      }
    }

    // Language-specific suggestions
    if (userPreferences?.language === 'malayalam') {
      if (!actions.find(a => a.type === 'notification' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_7`,
          type: 'notification',
          title: 'Malayalam Support',
          description: 'I can provide assistance in Malayalam. Would you like me to switch to Malayalam for better communication?',
          priority: 'low',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'malayalam_preference' }
        });
      }
    }

    // Session-based suggestions
    if (sessionInfo?.messageCount > 10 && sessionInfo?.topics?.length > 2) {
      if (!actions.find(a => a.type === 'recommendation' && a.status === 'pending')) {
        newActions.push({
          id: `action_${Date.now()}_8`,
          type: 'recommendation',
          title: 'Session Summary',
          description: 'You\'ve had an active session. Would you like me to generate a summary of our conversation and key insights?',
          priority: 'low',
          status: 'pending',
          timestamp: new Date().toISOString(),
          data: { trigger: 'active_session' }
        });
      }
    }

    return newActions;
  }, [actions]);

  // Add new actions
  const addActions = useCallback((newActions: AutonomousAction[]) => {
    setActions(prev => [...prev, ...newActions]);
  }, []);

  // Execute an action
  const executeAction = useCallback((action: AutonomousAction) => {
    setActions(prev => prev.map(a => 
      a.id === action.id 
        ? { ...a, status: 'in_progress' as const }
        : a
    ));

    // Simulate action execution
    setTimeout(() => {
      setActions(prev => prev.map(a => 
        a.id === action.id 
          ? { ...a, status: 'completed' as const }
          : a
      ));
    }, 2000);
  }, []);

  // Dismiss an action
  const dismissAction = useCallback((actionId: string) => {
    setActions(prev => prev.filter(a => a.id !== actionId));
  }, []);

  // Clear completed actions
  const clearCompletedActions = useCallback(() => {
    setActions(prev => prev.filter(a => a.status !== 'completed'));
  }, []);

  // Get pending actions count
  const getPendingCount = useCallback(() => {
    return actions.filter(a => a.status === 'pending').length;
  }, [actions]);

  // Get urgent actions
  const getUrgentActions = useCallback(() => {
    return actions.filter(a => a.priority === 'urgent' && a.status === 'pending');
  }, [actions]);

  return {
    actions,
    visible,
    setVisible,
    generateActions,
    addActions,
    executeAction,
    dismissAction,
    clearCompletedActions,
    getPendingCount,
    getUrgentActions,
  };
}; 