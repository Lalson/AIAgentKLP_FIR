import React from 'react';
import { UserPreferences } from '../../hooks/useContext';

interface ChatSettingsProps {
  preferences: UserPreferences;
  onUpdatePreferences: (preferences: Partial<UserPreferences>) => void;
  onClose: () => void;
}

const ChatSettings: React.FC<ChatSettingsProps> = ({ 
  preferences, 
  onUpdatePreferences, 
  onClose 
}) => {
  return (
    <div style={{
      position: 'absolute',
      top: 0,
      left: 0,
      right: 0,
      bottom: 0,
      background: 'white',
      zIndex: 1002,
      display: 'flex',
      flexDirection: 'column',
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
      }}>
        <span>AI Agent Settings</span>
        <button
          onClick={onClose}
          style={{ background: 'none', border: 'none', color: 'white', fontSize: 20, cursor: 'pointer' }}
          aria-label="Close Settings"
        >
          ×
        </button>
      </div>

      {/* Settings Content */}
      <div style={{ flex: 1, overflowY: 'auto', padding: '1rem' }}>
        <div style={{ marginBottom: '1.5rem' }}>
          <h4 style={{ margin: '0 0 0.5rem 0', color: '#1e293b' }}>Language</h4>
          <select
            value={preferences.language}
            onChange={(e) => onUpdatePreferences({ language: e.target.value as 'english' | 'malayalam' })}
            aria-label="Select language preference"
            style={{
              width: '100%',
              padding: '0.5rem',
              border: '1px solid #cbd5e1',
              borderRadius: 8,
              fontSize: 14,
            }}
          >
            <option value="english">English</option>
            <option value="malayalam">Malayalam</option>
          </select>
        </div>

        <div style={{ marginBottom: '1.5rem' }}>
          <h4 style={{ margin: '0 0 0.5rem 0', color: '#1e293b' }}>Expertise Level</h4>
          <select
            value={preferences.expertise}
            onChange={(e) => onUpdatePreferences({ expertise: e.target.value as 'beginner' | 'intermediate' | 'expert' })}
            aria-label="Select expertise level"
            style={{
              width: '100%',
              padding: '0.5rem',
              border: '1px solid #cbd5e1',
              borderRadius: 8,
              fontSize: 14,
            }}
          >
            <option value="beginner">Beginner</option>
            <option value="intermediate">Intermediate</option>
            <option value="expert">Expert</option>
          </select>
        </div>

        <div style={{ marginBottom: '1.5rem' }}>
          <h4 style={{ margin: '0 0 0.5rem 0', color: '#1e293b' }}>Role</h4>
          <select
            value={preferences.role}
            onChange={(e) => onUpdatePreferences({ role: e.target.value as 'officer' | 'supervisor' | 'admin' })}
            aria-label="Select user role"
            style={{
              width: '100%',
              padding: '0.5rem',
              border: '1px solid #cbd5e1',
              borderRadius: 8,
              fontSize: 14,
            }}
          >
            <option value="officer">Police Officer</option>
            <option value="supervisor">Supervisor</option>
            <option value="admin">Administrator</option>
          </select>
        </div>

        <div style={{ marginBottom: '1.5rem' }}>
          <h4 style={{ margin: '0 0 0.5rem 0', color: '#1e293b' }}>Notifications</h4>
          <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: 14 }}>
            <input
              type="checkbox"
              checked={preferences.notifications}
              onChange={(e) => onUpdatePreferences({ notifications: e.target.checked })}
              style={{ width: 16, height: 16 }}
            />
            Enable notifications
          </label>
        </div>

        <div style={{ marginBottom: '1.5rem' }}>
          <h4 style={{ margin: '0 0 0.5rem 0', color: '#1e293b' }}>Auto Suggestions</h4>
          <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: 14 }}>
            <input
              type="checkbox"
              checked={preferences.autoSuggestions}
              onChange={(e) => onUpdatePreferences({ autoSuggestions: e.target.checked })}
              style={{ width: 16, height: 16 }}
            />
            Show quick suggestions
          </label>
        </div>

        <div style={{ marginBottom: '1.5rem' }}>
          <h4 style={{ margin: '0 0 0.5rem 0', color: '#1e293b' }}>About</h4>
          <div style={{ fontSize: 12, color: '#64748b', lineHeight: 1.5 }}>
            <p>AI Agent Version: 1.0.0</p>
            <p>This AI assistant helps with FIR classification, crime analysis, and police work.</p>
            <p>Your preferences are saved locally and help personalize your experience.</p>
          </div>
        </div>
      </div>

      {/* Footer */}
      <div style={{
        padding: '1rem',
        borderTop: '1px solid #e5e7eb',
        background: '#f8fafc',
      }}>
        <button
          onClick={onClose}
          style={{
            width: '100%',
            padding: '0.75rem',
            background: '#2563eb',
            color: 'white',
            border: 'none',
            borderRadius: 8,
            fontSize: 14,
            fontWeight: 600,
            cursor: 'pointer',
          }}
        >
          Save & Close
        </button>
      </div>
    </div>
  );
};

export default ChatSettings; 