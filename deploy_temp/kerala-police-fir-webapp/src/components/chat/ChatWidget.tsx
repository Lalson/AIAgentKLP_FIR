import React, { useState, useRef, useEffect } from 'react';
import { useChat } from '../../hooks/useChat';
import { useContext } from '../../hooks/useContext';
import { useAutonomousActions } from '../../hooks/useAutonomousActions';
import ChatSettings from './ChatSettings';
import AutonomousActions from './AutonomousActions';
import AnalyticsDashboard, { AnalyticsData } from '../analytics/AnalyticsDashboard';

const ChatWidget: React.FC = () => {
  const [open, setOpen] = useState(false);
  const [showSettings, setShowSettings] = useState(false);
  const [showAnalytics, setShowAnalytics] = useState(false);
  const { messages, sendMessage, isLoading, sessionContext } = useChat();
  const { preferences, updatePreferences } = useContext();
  const { 
    actions, 
    visible: showActions, 
    setVisible: setShowActions,
    generateActions,
    addActions,
    executeAction,
    dismissAction,
    getPendingCount
  } = useAutonomousActions();
  const [input, setInput] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Mock analytics data
  const mockAnalyticsData: AnalyticsData = {
    totalMessages: 1247,
    totalSessions: 89,
    averageResponseTime: 1.2,
    userSatisfaction: 0.94,
    topTopics: [
      { topic: 'FIR Classification', count: 456 },
      { topic: 'Crime Analysis', count: 234 },
      { topic: 'Investigation Support', count: 189 },
      { topic: 'General Queries', count: 156 },
      { topic: 'System Help', count: 98 }
    ],
    dailyUsage: [
      { date: '2024-01-01', messages: 45 },
      { date: '2024-01-02', messages: 67 },
      { date: '2024-01-03', messages: 89 },
      { date: '2024-01-04', messages: 123 },
      { date: '2024-01-05', messages: 156 },
      { date: '2024-01-06', messages: 134 },
      { date: '2024-01-07', messages: 178 }
    ],
    actionExecutions: [
      { action: 'FIR Classification', count: 234 },
      { action: 'Analytics Generation', count: 89 },
      { action: 'Investigation Planning', count: 67 },
      { action: 'Performance Review', count: 45 },
      { action: 'Session Summary', count: 23 }
    ],
    errorRate: 0.02,
    activeUsers: 45
  };

  useEffect(() => {
    if (open) {
      messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }
  }, [messages, open]);

  // Generate autonomous actions when messages change
  useEffect(() => {
    if (messages.length > 1) {
      const newActions = generateActions({
        messages,
        userPreferences: preferences,
        sessionInfo: sessionContext
      });
      if (newActions.length > 0) {
        addActions(newActions);
      }
    }
  }, [messages, preferences, sessionContext, generateActions, addActions]);

  const handleSend = () => {
    if (!input.trim() || isLoading) return;
    sendMessage(input);
    setInput('');
  };

  const handleSuggestionClick = (suggestion: string) => {
    sendMessage(suggestion);
  };

  const handleExecuteAction = (action: any) => {
    executeAction(action);
    // Send a message to the AI about the action
    sendMessage(`Execute action: ${action.title}`);
  };

  const pendingCount = getPendingCount();

  return (
    <>
      {/* Floating Button with Notification Badge */}
      {!open && (
        <div style={{ position: 'relative' }}>
          <button
            className="aiagent-chat-fab"
            onClick={() => setOpen(true)}
            style={{
              position: 'fixed',
              bottom: 24,
              right: 24,
              zIndex: 1000,
              borderRadius: '50%',
              width: 56,
              height: 56,
              background: '#2563eb',
              color: 'white',
              fontSize: 28,
              boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
              border: 'none',
              cursor: 'pointer',
            }}
            aria-label="Open AI Agent Chat"
          >
            💬
          </button>
          {/* Notification Badge for Autonomous Actions */}
          {pendingCount > 0 && (
            <div style={{
              position: 'absolute',
              top: -8,
              right: -8,
              background: '#ef4444',
              color: 'white',
              borderRadius: '50%',
              width: 24,
              height: 24,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: 12,
              fontWeight: 'bold',
              border: '2px solid white',
            }}>
              {pendingCount > 9 ? '9+' : pendingCount}
            </div>
          )}
        </div>
      )}
      {/* Chat Window */}
      {open && (
        <div
          className="aiagent-chat-widget"
          style={{
            position: 'fixed',
            bottom: 24,
            right: 24,
            zIndex: 1001,
            width: 350,
            maxWidth: '95vw',
            height: 480,
            background: 'white',
            borderRadius: 12,
            boxShadow: '0 4px 24px rgba(0,0,0,0.18)',
            display: 'flex',
            flexDirection: 'column',
          }}
        >
          {showSettings ? (
            <ChatSettings
              preferences={preferences}
              onUpdatePreferences={updatePreferences}
              onClose={() => setShowSettings(false)}
            />
          ) : showActions ? (
            <AutonomousActions
              actions={actions}
              onExecuteAction={handleExecuteAction}
              onDismissAction={dismissAction}
              visible={showActions}
              onClose={() => setShowActions(false)}
            />
          ) : showAnalytics ? (
            <AnalyticsDashboard
              data={mockAnalyticsData}
              visible={showAnalytics}
              onClose={() => setShowAnalytics(false)}
            />
          ) : (
            <>
              {/* Header */}
              <div style={{
                padding: '1rem',
                borderBottom: '1px solid #e5e7eb',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                background: '#2563eb',
                color: 'white',
                borderTopLeftRadius: 12,
                borderTopRightRadius: 12,
              }}>
                <span>AI Agent</span>
                <div style={{ display: 'flex', gap: 8 }}>
                  {/* Analytics Button */}
                  <button
                    onClick={() => setShowAnalytics(true)}
                    style={{ 
                      background: 'none', 
                      border: 'none', 
                      color: 'white', 
                      fontSize: 16, 
                      cursor: 'pointer',
                      padding: 4,
                    }}
                    aria-label="View Analytics"
                  >
                    📊
                  </button>
                  {/* Autonomous Actions Button */}
                  <button
                    onClick={() => setShowActions(true)}
                    style={{ 
                      background: 'none', 
                      border: 'none', 
                      color: 'white', 
                      fontSize: 16, 
                      cursor: 'pointer',
                      padding: 4,
                      position: 'relative',
                    }}
                    aria-label="View Autonomous Actions"
                  >
                    🤖
                    {pendingCount > 0 && (
                      <span style={{
                        position: 'absolute',
                        top: -4,
                        right: -4,
                        background: '#ef4444',
                        color: 'white',
                        borderRadius: '50%',
                        width: 16,
                        height: 16,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontSize: 10,
                        fontWeight: 'bold',
                      }}>
                        {pendingCount > 9 ? '9+' : pendingCount}
                      </span>
                    )}
                  </button>
                  {/* Settings Button */}
                  <button
                    onClick={() => setShowSettings(true)}
                    style={{ 
                      background: 'none', 
                      border: 'none', 
                      color: 'white', 
                      fontSize: 16, 
                      cursor: 'pointer',
                      padding: 4,
                    }}
                    aria-label="Open Settings"
                  >
                    ⚙️
                  </button>
                  {/* Close Button */}
                  <button
                    onClick={() => setOpen(false)}
                    style={{ background: 'none', border: 'none', color: 'white', fontSize: 20, cursor: 'pointer' }}
                    aria-label="Close Chat"
                  >
                    ×
                  </button>
                </div>
              </div>
              {/* Messages */}
              <div style={{ flex: 1, overflowY: 'auto', padding: '1rem', background: '#f8fafc' }}>
                {messages.map((msg) => (
                  <div key={msg.id} style={{
                    marginBottom: 12,
                    display: 'flex',
                    flexDirection: msg.type === 'user' ? 'row-reverse' : 'row',
                    alignItems: 'flex-end',
                  }}>
                    <div style={{
                      background: msg.type === 'user' ? '#2563eb' : msg.type === 'error' ? '#ef4444' : '#e0e7ef',
                      color: msg.type === 'user' ? 'white' : msg.type === 'error' ? 'white' : '#1e293b',
                      borderRadius: 16,
                      padding: '0.5rem 1rem',
                      maxWidth: '75%',
                      fontSize: 15,
                      boxShadow: '0 1px 4px rgba(0,0,0,0.04)',
                    }}>
                      {msg.text}
                    </div>
                    <div style={{ fontSize: 10, color: '#64748b', margin: msg.type === 'user' ? '0 8px 0 0' : '0 0 0 8px' }}>
                      {new Date(msg.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </div>
                  </div>
                ))}
                {/* Suggestions */}
                {messages.length > 0 && messages[messages.length - 1].type === 'ai' && messages[messages.length - 1].suggestions && preferences.autoSuggestions && (
                  <div style={{ marginTop: 8 }}>
                    <div style={{ fontSize: 12, color: '#64748b', marginBottom: 4 }}>Quick suggestions:</div>
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4 }}>
                      {messages[messages.length - 1].suggestions?.map((suggestion, index) => (
                        <button
                          key={index}
                          onClick={() => handleSuggestionClick(suggestion)}
                          style={{
                            background: '#f1f5f9',
                            border: '1px solid #cbd5e1',
                            borderRadius: 12,
                            padding: '0.25rem 0.5rem',
                            fontSize: 12,
                            cursor: 'pointer',
                            color: '#475569',
                          }}
                        >
                          {suggestion}
                        </button>
                      ))}
                    </div>
                  </div>
                )}
                {/* Loading indicator */}
                {isLoading && (
                  <div style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: 8,
                    padding: '0.5rem 1rem',
                    background: '#e0e7ef',
                    borderRadius: 16,
                    maxWidth: '75%',
                    fontSize: 15,
                  }}>
                    <div style={{ display: 'flex', gap: 2 }}>
                      <div style={{ width: 4, height: 4, background: '#64748b', borderRadius: '50%', animation: 'bounce 1.4s infinite ease-in-out' }}></div>
                      <div style={{ width: 4, height: 4, background: '#64748b', borderRadius: '50%', animation: 'bounce 1.4s infinite ease-in-out 0.2s' }}></div>
                      <div style={{ width: 4, height: 4, background: '#64748b', borderRadius: '50%', animation: 'bounce 1.4s infinite ease-in-out 0.4s' }}></div>
                    </div>
                    <span style={{ color: '#64748b' }}>AI is typing...</span>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>
              {/* Input */}
              <div style={{ padding: '0.75rem', borderTop: '1px solid #e5e7eb', background: '#f1f5f9' }}>
                <form
                  onSubmit={e => {
                    e.preventDefault();
                    handleSend();
                  }}
                  style={{ display: 'flex', gap: 8 }}
                >
                  <input
                    type="text"
                    value={input}
                    onChange={e => setInput(e.target.value)}
                    placeholder={isLoading ? "AI is thinking..." : "Type your message..."}
                    style={{ flex: 1, borderRadius: 8, border: '1px solid #cbd5e1', padding: '0.5rem', fontSize: 15 }}
                    disabled={isLoading}
                    autoFocus
                  />
                  <button
                    type="submit"
                    style={{ 
                      background: isLoading ? '#94a3b8' : '#2563eb', 
                      color: 'white', 
                      border: 'none', 
                      borderRadius: 8, 
                      padding: '0.5rem 1rem', 
                      fontWeight: 600, 
                      cursor: isLoading ? 'not-allowed' : 'pointer' 
                    }}
                    disabled={!input.trim() || isLoading}
                  >
                    Send
                  </button>
                </form>
              </div>
            </>
          )}
        </div>
      )}
      <style>
        {`
          @keyframes bounce {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
          }
        `}
      </style>
    </>
  );
};

export default ChatWidget;