import React, { useState } from 'react';

export interface AnalyticsData {
  totalMessages: number;
  totalSessions: number;
  averageResponseTime: number;
  userSatisfaction: number;
  topTopics: Array<{ topic: string; count: number }>;
  dailyUsage: Array<{ date: string; messages: number }>;
  actionExecutions: Array<{ action: string; count: number }>;
  errorRate: number;
  activeUsers: number;
}

interface AnalyticsDashboardProps {
  data: AnalyticsData;
  visible: boolean;
  onClose: () => void;
}

const AnalyticsDashboard: React.FC<AnalyticsDashboardProps> = ({
  data,
  visible,
  onClose
}) => {
  const [selectedPeriod, setSelectedPeriod] = useState<'day' | 'week' | 'month'>('week');

  if (!visible) return null;

  const formatNumber = (num: number) => {
    return new Intl.NumberFormat().format(num);
  };

  const formatTime = (seconds: number) => {
    return `${seconds.toFixed(1)}s`;
  };

  const formatPercentage = (value: number) => {
    return `${(value * 100).toFixed(1)}%`;
  };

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
        width: '95%',
        maxWidth: 1000,
        maxHeight: '90vh',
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
            <span>📊</span>
            <span>AI Agent Analytics</span>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            <select
              value={selectedPeriod}
              onChange={(e) => setSelectedPeriod(e.target.value as 'day' | 'week' | 'month')}
              aria-label="Select time period for analytics"
              style={{
                background: 'rgba(255, 255, 255, 0.2)',
                border: 'none',
                color: 'white',
                padding: '0.5rem',
                borderRadius: 6,
                fontSize: 14,
              }}
            >
              <option value="day">Last 24 Hours</option>
              <option value="week">Last 7 Days</option>
              <option value="month">Last 30 Days</option>
            </select>
            <button
              onClick={onClose}
              style={{ background: 'none', border: 'none', color: 'white', fontSize: 20, cursor: 'pointer' }}
              aria-label="Close Analytics"
            >
              ×
            </button>
          </div>
        </div>

        {/* Content */}
        <div style={{ flex: 1, overflowY: 'auto', padding: '1rem' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '1rem', marginBottom: '2rem' }}>
            {/* Key Metrics */}
            <div style={{
              background: '#f8fafc',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 14, color: '#6b7280' }}>Total Messages</h3>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1e293b' }}>
                {formatNumber(data.totalMessages)}
              </div>
            </div>

            <div style={{
              background: '#f8fafc',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 14, color: '#6b7280' }}>Active Sessions</h3>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1e293b' }}>
                {formatNumber(data.totalSessions)}
              </div>
            </div>

            <div style={{
              background: '#f8fafc',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 14, color: '#6b7280' }}>Avg Response Time</h3>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1e293b' }}>
                {formatTime(data.averageResponseTime)}
              </div>
            </div>

            <div style={{
              background: '#f8fafc',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 14, color: '#6b7280' }}>User Satisfaction</h3>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1e293b' }}>
                {formatPercentage(data.userSatisfaction)}
              </div>
            </div>

            <div style={{
              background: '#f8fafc',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 14, color: '#6b7280' }}>Active Users</h3>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1e293b' }}>
                {formatNumber(data.activeUsers)}
              </div>
            </div>

            <div style={{
              background: '#f8fafc',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 14, color: '#6b7280' }}>Error Rate</h3>
              <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1e293b' }}>
                {formatPercentage(data.errorRate)}
              </div>
            </div>
          </div>

          {/* Detailed Analytics */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))', gap: '1rem' }}>
            {/* Top Topics */}
            <div style={{
              background: 'white',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 1rem 0', fontSize: 16, color: '#1e293b' }}>Top Conversation Topics</h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
                {data.topTopics.map((topic, index) => (
                  <div key={topic.topic} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: 14, color: '#374151' }}>{topic.topic}</span>
                    <span style={{ fontSize: 14, fontWeight: 'bold', color: '#1e293b' }}>{topic.count}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Action Executions */}
            <div style={{
              background: 'white',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
            }}>
              <h3 style={{ margin: '0 0 1rem 0', fontSize: 16, color: '#1e293b' }}>Autonomous Actions</h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
                {data.actionExecutions.map((action, index) => (
                  <div key={action.action} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: 14, color: '#374151' }}>{action.action}</span>
                    <span style={{ fontSize: 14, fontWeight: 'bold', color: '#1e293b' }}>{action.count}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Daily Usage Chart */}
            <div style={{
              background: 'white',
              borderRadius: 8,
              padding: '1rem',
              border: '1px solid #e5e7eb',
              gridColumn: 'span 2',
            }}>
              <h3 style={{ margin: '0 0 1rem 0', fontSize: 16, color: '#1e293b' }}>Daily Message Volume</h3>
              <div style={{ display: 'flex', alignItems: 'end', gap: 4, height: 100 }}>
                {data.dailyUsage.map((day, index) => {
                  const maxMessages = Math.max(...data.dailyUsage.map(d => d.messages));
                  const height = maxMessages > 0 ? (day.messages / maxMessages) * 80 : 0;
                  return (
                    <div key={day.date} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', flex: 1 }}>
                      <div style={{
                        background: '#2563eb',
                        width: '100%',
                        height: `${height}px`,
                        borderRadius: '4px 4px 0 0',
                        minHeight: 4,
                      }} />
                      <span style={{ fontSize: 10, color: '#6b7280', marginTop: 4 }}>
                        {new Date(day.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                      </span>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>

          {/* Insights */}
          <div style={{
            background: '#f0f9ff',
            borderRadius: 8,
            padding: '1rem',
            marginTop: '1rem',
            border: '1px solid #0ea5e9',
          }}>
            <h3 style={{ margin: '0 0 0.5rem 0', fontSize: 16, color: '#0c4a6e' }}>💡 AI Agent Insights</h3>
            <ul style={{ margin: 0, paddingLeft: '1.5rem', color: '#0c4a6e' }}>
              <li>Most users engage with FIR classification features</li>
              <li>Response times are within acceptable limits</li>
              <li>User satisfaction is high at {formatPercentage(data.userSatisfaction)}</li>
              <li>Autonomous actions are being utilized effectively</li>
            </ul>
          </div>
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
            Analytics data is updated in real-time. Last updated: {new Date().toLocaleString()}
          </div>
        </div>
      </div>
    </div>
  );
};

export default AnalyticsDashboard; 