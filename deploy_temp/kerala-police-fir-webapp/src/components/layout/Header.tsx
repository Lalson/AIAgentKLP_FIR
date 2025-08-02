import React, { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';

const Header: React.FC = () => {
  console.log('Header component rendering...');
  
  const location = useLocation();
  const { user, logout, isAuthenticated } = useAuth();
  const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  const handleMenu = (event: React.MouseEvent<HTMLElement>) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = async () => {
    await logout();
    handleClose();
  };

  const toggleMobileMenu = () => {
    setIsMobileMenuOpen(!isMobileMenuOpen);
  };

  const isActive = (path: string) => location.pathname === path;

  const navItems = [
    { label: 'Home', path: '/' },
    { label: 'Demo', path: '/demo' },
    { label: 'Dashboard', path: '/dashboard', requiresAuth: true },
    { label: 'About', path: '/about' },
  ];

  return (
    <header style={{
      backgroundColor: '#1e40af',
      color: 'white',
      position: 'sticky',
      top: 0,
      zIndex: 1000,
      boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
      minHeight: '64px',
      display: 'flex',
      alignItems: 'center'
    }}>
      <div style={{
        maxWidth: '1200px',
        margin: '0 auto',
        padding: '0 2rem',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        width: '100%'
      }}>
        {/* Logo and Brand */}
        <Link to="/" style={{ textDecoration: 'none', color: 'inherit' }}>
          <div style={{ display: 'flex', alignItems: 'center' }}>
            <h1 style={{
              margin: 0,
              fontSize: '1.5rem',
              fontWeight: 700,
              background: 'linear-gradient(45deg, #ffffff 30%, #f0f0f0 90%)',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              textShadow: '0 2px 4px rgba(0,0,0,0.1)'
            }}>
              Kerala Police FIR
            </h1>
            <span style={{
              marginLeft: '0.5rem',
              opacity: 0.8,
              fontSize: '0.875rem',
              display: 'none'
            }}>
              AI Classification System
            </span>
          </div>
        </Link>

        {/* Desktop Navigation */}
        <nav style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
          {navItems.map((item) => {
            if (item.requiresAuth && !isAuthenticated) return null;
            return (
              <Link
                key={item.path}
                to={item.path}
                style={{
                  color: 'white',
                  textDecoration: 'none',
                  padding: '0.5rem 1rem',
                  borderRadius: '4px',
                  fontWeight: isActive(item.path) ? 600 : 400,
                  borderBottom: isActive(item.path) ? '2px solid white' : 'none',
                  transition: 'background-color 0.3s ease'
                }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.backgroundColor = 'rgba(255,255,255,0.1)';
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.backgroundColor = 'transparent';
                }}
              >
                {item.label}
              </Link>
            );
          })}

          {/* Authentication Section */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            {isAuthenticated ? (
              <>
                <span style={{ display: 'none' }}>
                  {user?.email}
                </span>
                <div style={{ position: 'relative' }}>
                  <button
                    onClick={handleMenu}
                    style={{
                      background: 'none',
                      border: 'none',
                      color: 'white',
                      cursor: 'pointer',
                      padding: '0.5rem',
                      borderRadius: '50%',
                      width: '32px',
                      height: '32px',
                      backgroundColor: '#f97316',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontSize: '1rem',
                      fontWeight: 'bold'
                    }}
                  >
                    {user?.email?.charAt(0).toUpperCase()}
                  </button>
                  {anchorEl && (
                    <div style={{
                      position: 'absolute',
                      top: '100%',
                      right: 0,
                      backgroundColor: 'white',
                      borderRadius: '8px',
                      boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
                      minWidth: '200px',
                      zIndex: 1000
                    }}>
                      <Link to="/dashboard" style={{
                        display: 'block',
                        padding: '0.75rem 1rem',
                        color: '#374151',
                        textDecoration: 'none',
                        borderBottom: '1px solid #e5e7eb'
                      }} onClick={handleClose}>
                        Dashboard
                      </Link>
                      <Link to="/search" style={{
                        display: 'block',
                        padding: '0.75rem 1rem',
                        color: '#374151',
                        textDecoration: 'none',
                        borderBottom: '1px solid #e5e7eb'
                      }} onClick={handleClose}>
                        Search FIRs
                      </Link>
                      <Link to="/analytics" style={{
                        display: 'block',
                        padding: '0.75rem 1rem',
                        color: '#374151',
                        textDecoration: 'none',
                        borderBottom: '1px solid #e5e7eb'
                      }} onClick={handleClose}>
                        Analytics
                      </Link>
                      <button onClick={handleLogout} style={{
                        display: 'block',
                        width: '100%',
                        padding: '0.75rem 1rem',
                        color: '#374151',
                        textDecoration: 'none',
                        border: 'none',
                        background: 'none',
                        cursor: 'pointer',
                        textAlign: 'left'
                      }}>
                        Logout
                      </button>
                    </div>
                  )}
                </div>
              </>
            ) : (
              <>
                <Link to="/login" style={{
                  color: 'white',
                  textDecoration: 'none',
                  padding: '0.5rem 1rem',
                  border: '1px solid rgba(255,255,255,0.5)',
                  borderRadius: '4px',
                  transition: 'all 0.3s ease'
                }}>
                  Login
                </Link>
                <Link to="/signup" style={{
                  color: 'white',
                  textDecoration: 'none',
                  padding: '0.5rem 1rem',
                  backgroundColor: '#f97316',
                  borderRadius: '4px',
                  transition: 'background-color 0.3s ease'
                }}>
                  Sign Up
                </Link>
              </>
            )}

            {/* Mobile Menu Button */}
            <button
              onClick={toggleMobileMenu}
              style={{
                display: 'none',
                background: 'none',
                border: 'none',
                color: 'white',
                cursor: 'pointer',
                padding: '0.5rem'
              }}
            >
              ☰
            </button>
          </div>
        </nav>
      </div>

      {/* Mobile Menu */}
      {isMobileMenuOpen && (
        <div style={{
          backgroundColor: '#1e3a8a',
          padding: '1rem',
          borderTop: '1px solid rgba(255,255,255,0.1)'
        }}>
          {navItems.map((item) => {
            if (item.requiresAuth && !isAuthenticated) return null;
            return (
              <Link
                key={item.path}
                to={item.path}
                style={{
                  display: 'block',
                  color: 'white',
                  textDecoration: 'none',
                  padding: '0.75rem 0',
                  borderBottom: '1px solid rgba(255,255,255,0.1)'
                }}
                onClick={() => setIsMobileMenuOpen(false)}
              >
                {item.label}
              </Link>
            );
          })}
        </div>
      )}
    </header>
  );
};

export default Header; 