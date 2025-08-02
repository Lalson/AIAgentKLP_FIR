import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import Header from './components/layout/Header';
import Footer from './components/layout/Footer';
import Home from './pages/Home';
import Demo from './components/landing/Demo';
import { useAuth } from './hooks/useAuth';
import ChatWidget from './components/chat/ChatWidget';

// Create a client
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
});

// Protected Route Component
const ProtectedRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    return (
      <div style={{ 
        display: 'flex', 
        justifyContent: 'center', 
        alignItems: 'center', 
        minHeight: '100vh',
        backgroundColor: '#f8fafc',
        color: '#1e293b'
      }}>
        <div>Loading...</div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
};

// Main App Component
const App: React.FC = () => {
  console.log('App component rendering...');
  
  return (
    <QueryClientProvider client={queryClient}>
      <Router>
        <div style={{
          display: 'flex',
          flexDirection: 'column',
          minHeight: '100vh',
          backgroundColor: '#f8fafc'
        }}>
          <Header />
          <main style={{ flexGrow: 1 }}>
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/demo" element={<Demo />} />
              <Route path="/about" element={<div style={{ padding: '2rem', textAlign: 'center' }}>About Page - Coming Soon</div>} />
              <Route path="/login" element={<div style={{ padding: '2rem', textAlign: 'center' }}>Login Page - Coming Soon</div>} />
              <Route path="/signup" element={<div style={{ padding: '2rem', textAlign: 'center' }}>Signup Page - Coming Soon</div>} />
              <Route 
                path="/dashboard" 
                element={
                  <ProtectedRoute>
                    <div style={{ padding: '2rem', textAlign: 'center' }}>Dashboard Page - Coming Soon</div>
                  </ProtectedRoute>
                } 
              />
              <Route 
                path="/search" 
                element={
                  <ProtectedRoute>
                    <div style={{ padding: '2rem', textAlign: 'center' }}>Search Page - Coming Soon</div>
                  </ProtectedRoute>
                } 
              />
              <Route 
                path="/analytics" 
                element={
                  <ProtectedRoute>
                    <div style={{ padding: '2rem', textAlign: 'center' }}>Analytics Page - Coming Soon</div>
                  </ProtectedRoute>
                } 
              />
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </main>
          <Footer />
          {/* AI Agent Chat Widget - Floating on all pages */}
          <ChatWidget />
        </div>
      </Router>
    </QueryClientProvider>
  );
};

export default App;
