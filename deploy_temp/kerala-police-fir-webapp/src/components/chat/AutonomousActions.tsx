import React, { useState } from 'react';

export interface AutonomousAction {
  id: string;
  type: 'fir_classification' | 'analytics' | 'investigation' | 'notification' | 'recommendation';
  title: string;
  description: string;
  priority: 'low' | 'medium' | 'high' | 'urgent';
  status: 'pending' | 'in_progress' | 'completed' | 'failed';
  timestamp: string;
  data?: any;
  onExecute?: () => void;
  onDismiss?: () => void;
}

interface AutonomousActionsProps {
  actions: AutonomousAction[];
  onExecuteAction: (action: AutonomousAction) => void;
  onDismissAction: (actionId: string) => void;
  visible: boolean;
  onClose: () => void;
}

const AutonomousActions: React.FC<AutonomousActionsProps> = ({
  actions,
  onExecuteAction,
  onDismissAction,
  visible,
  onClose
}) => {
  const [selectedAction, setSelectedAction] = useState<AutonomousAction | null>(null);

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'urgent': return '#ef4444';
      case 'high': return '#f97316';
      case 'medium': return '#eab308';
      case 'low': return '#22c55e';
      default: return '#6b7280';
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'pending': return '⏳';
      case 'in_progress': return '🔄';
      case 'completed': return '✅';
      case 'failed': return '❌';
      default: return '📋';
    }
  };

  const getTypeIcon = (type: string) => {
    switch (type) {
      case 'fir_classification': return '📄';
      case 'analytics': return '📊';
      case 'investigation': return '🔍';
      case 'notification': return '🔔';
      case 'recommendation': return '💡';
      default: return '⚡';
    }
  };

  if (!visible) return null;

  return (
    <div style={{
      position: 'fixed',
      top: 0,
      left: 0,
      right: 0,
      bottom: 0,
      background: 'rgba(0, 0, 0, 0.5)',
      zIndex: 1003,
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
    }}>
      <div style={{
        background: 'white',
        borderRadius: 12,
        width: '90%',
        maxWidth: 600,
        maxHeight: '80vh',
        display: 'flex',
        flexDirection: 'column',
        boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.1)',
      }}>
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
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <span>🤖</span>
            <span>Autonomous Actions</span>
            {actions.length > 0 && (
              <span style={{
                background: 'rgba(255, 255, 255, 0.2)',
                borderRadius: 12,
                padding: '0.25rem 0.5rem',
                fontSize: 12,
              }}>
                {actions.length}
              </span>
            )}
          </div>
          <button
            onClick={onClose}
            style={{ background: 'none', border: 'none', color: 'white', fontSize: 20, cursor: 'pointer' }}
            aria-label="Close Autonomous Actions"
          >
            ×
          </button>
        </div>

        {/* Content */}
        <div style={{ flex: 1, overflowY: 'auto', padding: '1rem' }}>
          {actions.length === 0 ? (
            <div style={{
              textAlign: 'center',
              padding: '2rem',
              color: '#6b7280',
            }}>
              <div style={{ fontSize: 48, marginBottom: '1rem' }}>🤖</div>
              <h3>No Autonomous Actions</h3>
              <p>The AI agent will suggest actions based on your interactions and system analysis.</p>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              {actions.map((action) => (
                <div
                  key={action.id}
                  style={{
                    border: '1px solid #e5e7eb',
                    borderRadius: 8,
                    padding: '1rem',
                    background: selectedAction?.id === action.id ? '#f8fafc' : 'white',
                    cursor: 'pointer',
                    transition: 'all 0.2s',
                  }}
                  onClick={() => setSelectedAction(action)}
                >
                  <div style={{ display: 'flex', alignItems: 'flex-start', gap: 12 }}>
                    <div style={{ fontSize: 24 }}>
                      {getTypeIcon(action.type)}
                    </div>
                    <div style={{ flex: 1 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 4 }}>
                        <h4 style={{ margin: 0, fontSize: 16, fontWeight: 600 }}>
                          {action.title}
                        </h4>
                        <span style={{
                          background: getPriorityColor(action.priority),
                          color: 'white',
                          padding: '0.25rem 0.5rem',
                          borderRadius: 12,
                          fontSize: 10,
                          fontWeight: 600,
                        }}>
                          {action.priority.toUpperCase()}
                        </span>
                        <span style={{ fontSize: 16 }}>
                          {getStatusIcon(action.status)}
                        </span>
                      </div>
                      <p style={{ margin: '0.5rem 0', color: '#6b7280', fontSize: 14 }}>
                        {action.description}
                      </p>
                      <div style={{ fontSize: 12, color: '#9ca3af' }}>
                        {new Date(action.timestamp).toLocaleString()}
                      </div>
                    </div>
                  </div>

                  {/* Action Buttons */}
                  <div style={{ display: 'flex', gap: 8, marginTop: 12 }}>
                    <button
                      onClick={(e) => {
                        e.stopPropagation();
                        onExecuteAction(action);
                      }}
                      disabled={action.status === 'completed' || action.status === 'in_progress'}
                      style={{
                        background: action.status === 'completed' ? '#22c55e' : '#2563eb',
                        color: 'white',
                        border: 'none',
                        borderRadius: 6,
                        padding: '0.5rem 1rem',
                        fontSize: 12,
                        fontWeight: 600,
                        cursor: action.status === 'completed' ? 'default' : 'pointer',
                        opacity: action.status === 'completed' ? 0.7 : 1,
                      }}
                    >
                      {action.status === 'completed' ? 'Completed' : 'Execute'}
                    </button>
                    <button
                      onClick={(e) => {
                        e.stopPropagation();
                        onDismissAction(action.id);
                      }}
                      style={{
                        background: '#f3f4f6',
                        color: '#6b7280',
                        border: '1px solid #d1d5db',
                        borderRadius: 6,
                        padding: '0.5rem 1rem',
                        fontSize: 12,
                        cursor: 'pointer',
                      }}
                    >
                      Dismiss
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Footer */}
        <div style={{
          padding: '1rem',
          borderTop: '1px solid #e5e7eb',
          background: '#f8fafc',
          borderBottomLeftRadius: 12,
          borderBottomRightRadius: 12,
        }}>
          <div style={{ fontSize: 12, color: '#6b7280', textAlign: 'center' }}>
            AI Agent autonomously suggests actions based on your interactions and system analysis.
          </div>
        </div>
      </div>
    </div>
  );
};

export default AutonomousActions; 